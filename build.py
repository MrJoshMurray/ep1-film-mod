#!/usr/bin/env python3
"""Build the experimental Olympus PEN E-P1 6-Slot Film Simulation + no-IBIS firmware (BODY 1.9) from stock 1.4."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import struct
from pathlib import Path
from typing import Any

import container

HERE = Path(__file__).resolve().parent
LAYOUT = (
    (0x0, 0x0100, 0x40060000, 5373888),
    (0x520000, 0x0101, 0x40700000, 14680000),
    (0x1320000, 0x0106, 0x41500000, 2490304),
    (0x1580000, 0x0102, 0x40580000, 1572800),
)
SIZE = 24182848
TAIL_SIZE = 65600
CARD_PATH = Path("DCOLYMP") / "E0689999.BIN"


def digest(data: bytes) -> str:
    """Return the SHA-256 of ``data`` as lower-case hexadecimal."""
    return hashlib.sha256(data).hexdigest()


def validate_image(data: bytes, model_hex: str = "0680", build_hex: str = "1402") -> container.Container:
    """Parse an E-P1 firmware 1.4 container and check its block layout, checksums and OM tail."""
    if len(data) != SIZE:
        raise ValueError("wrong E-P1 container size")
    image = container.parse(data)
    if len(image.blocks) != len(LAYOUT):
        raise ValueError("wrong number of OE blocks")
    for block, expected in zip(image.blocks, LAYOUT):
        if (block.offset, block.kind, block.load_address, len(block.payload)) != expected:
            raise ValueError("unexpected OE block layout")
        if block.header[2:4] != bytes.fromhex(model_hex):
            raise ValueError("wrong OE block model")
        if block.header[:28] != block.trailer[:28]:
            raise ValueError("OE header and trailer differ")
        if not block.checksum_ok:
            raise ValueError("invalid OE block checksum")
    if struct.unpack_from("<H", image.blocks[0].header, 16)[0] != int(build_hex, 16):
        raise ValueError("wrong main block build")
    if len(image.tail) != TAIL_SIZE or not image.tail.startswith(b"OM\x06\x80"):
        raise ValueError("unexpected OM tail")
    return image


def _check_curve_monotonic_10bit(data: bytes, patch_id: str) -> None:
    if len(data) != 512:
        raise ValueError(f"{patch_id}: expected 512-byte curve")
    values = struct.unpack("<256H", data)
    if any(v > 1023 for v in values):
        raise ValueError(f"{patch_id}: curve value exceeds 10-bit maximum 1023")
    if any(left > right for left, right in zip(values, values[1:])):
        raise ValueError(f"{patch_id}: curve is not monotonically non-decreasing")


def _scale_radial_vignette(stock_slice: bytes, spec: dict[str, float | int]) -> bytes:
    """Scale a 64-entry Q10 radial vignette table toward 1024 (open center, gentle corner falloff)."""
    stock_vig = struct.unpack("<64H", stock_slice)
    depth_scale = float(spec["depth_scale"])
    min_gain = int(spec["min_gain"])
    max_gain = int(spec["max_gain"])
    gentle: list[int] = []
    for value in stock_vig:
        scaled = int(round(float(max_gain) - depth_scale * (float(max_gain) - float(value))))
        gentle.append(max(min_gain, min(max_gain, scaled)))
    for idx in range(1, len(gentle)):
        if gentle[idx] > gentle[idx - 1]:
            gentle[idx] = gentle[idx - 1]
    return struct.pack("<64H", *gentle)


def build(description: dict[str, Any], stock: bytes) -> tuple[bytes, dict[int, int]]:
    """Apply all verified patches from ``description`` to ``stock`` and validate the output container."""
    if digest(stock) != description["base_sha256"]:
        raise ValueError("stock SHA-256 does not match OLY_E_068_1402_0000_0000.BIN")
    original = validate_image(stock, description["model"], description["build"])
    stock_payloads = [block.payload for block in original.blocks]
    payloads = [bytearray(payload) for payload in stock_payloads]

    for ctx in description.get("context_checks", ()):
        ctx_id = str(ctx["id"])
        ctx_blk = int(ctx["block"])
        ctx_off = int(str(ctx["offset"]), 0)
        ctx_len = int(ctx["length"])
        if digest(stock_payloads[ctx_blk][ctx_off : ctx_off + ctx_len]) != ctx["expect_sha256"]:
            raise ValueError(f"{ctx_id}: surrounding stock instructions do not match expected SHA-256")

    seen_ranges: dict[int, list[tuple[int, int, str]]] = {0: [], 1: [], 2: [], 3: []}
    expected_file = bytearray(stock)

    for patch in description["patches"]:
        patch_id = str(patch["id"])
        block_idx = int(patch["block"])
        offset = int(str(patch["offset"]), 0)
        length = int(patch["length"])
        if block_idx not in (0, 1):
            raise ValueError(f"{patch_id}: only blocks 0 and 1 may be modified")
        if offset < 0 or offset + length > len(payloads[block_idx]):
            raise ValueError(f"{patch_id}: patch range lies outside block {block_idx}")
        for prev_start, prev_end, prev_id in seen_ranges[block_idx]:
            if not (offset + length <= prev_start or offset >= prev_end):
                raise ValueError(f"{patch_id} overlaps with {prev_id}")
        seen_ranges[block_idx].append((offset, offset + length, patch_id))

        before_slice = stock_payloads[block_idx][offset : offset + length]
        if digest(before_slice) != patch["expect_sha256"]:
            raise ValueError(f"{patch_id}: stock bytes at {offset:#x} do not match expected SHA-256")

        if "copy_from_block0_offset" in patch:
            src_offset = int(str(patch["copy_from_block0_offset"]), 0)
            replacement = stock_payloads[0][src_offset : src_offset + length]
            if digest(replacement) != patch["copy_expect_sha256"]:
                raise ValueError(f"{patch_id}: stock source curve SHA-256 mismatch")
        elif "scale_vignette_from_stock" in patch:
            replacement = _scale_radial_vignette(before_slice, patch["scale_vignette_from_stock"])
        else:
            replacement = bytes.fromhex(patch["new_hex"])

        if len(replacement) != length:
            raise ValueError(f"{patch_id}: replacement length mismatch")
        if length == 512:
            _check_curve_monotonic_10bit(replacement, patch_id)
        if patch_id == "cine800_gentle_radial_vignette":
            vig = struct.unpack("<64H", replacement)
            if vig[0] != 1024 or any(v < 1 or v > 1024 for v in vig) or any(a < b for a, b in zip(vig, vig[1:])):
                raise ValueError(f"{patch_id}: invalid 64-entry radial vignette table")
        if patch_id == "leica_m_monochrome_filter_matrix":
            mat = struct.unpack("<9h", replacement)
            if (sum(mat[0:3]), sum(mat[3:6]), sum(mat[6:9])) != (256, 256, 256):
                raise ValueError(f"{patch_id}: 3x3 matrix rows must each sum to 256")

        payloads[block_idx][offset : offset + length] = replacement

        blk = original.blocks[block_idx]
        for i, byte_val in enumerate(replacement):
            row, lane = divmod(offset + i, container.ROW)
            pos = blk.offset + container.HEADER_SIZE + row * container.ROW + container.LANES[lane]
            expected_file[pos] = byte_val ^ 0xFF

    # Verify sharp + blur diffusion weights sum to 256 in both Live View and Still paths
    for s_off, b_off in ((0x3A3634, 0x3A363A), (0x3DE459, 0x3DE45F)):
        w_sharp = struct.unpack_from("<H", payloads[0], s_off)[0]
        w_blur = payloads[0][b_off]
        if w_sharp + w_blur != 256 or w_blur >= 128:
            raise ValueError(f"diffusion weights at {s_off:#x} ({w_sharp} + {w_blur}) do not sum to 256")

    result = container.serialize(original.with_payloads([bytes(p) for p in payloads]))
    rebuilt = validate_image(result, description["model"], description["build"])
    if rebuilt.tail != original.tail:
        raise ValueError("OM tail changed")

    changed_payload_bytes: dict[int, int] = {}
    for idx, (before, after) in enumerate(zip(original.blocks, rebuilt.blocks)):
        if before.header != after.header or before.trailer[:28] != after.trailer[:28]:
            raise ValueError("OE block metadata changed")
        if after.payload != bytes(payloads[idx]):
            raise ValueError(f"block {idx} payload round-trip mismatch")
        if idx in (2, 3) and before.trailer != after.trailer:
            raise ValueError(f"untouched block {idx} trailer changed")
        if idx in (0, 1):
            chk_pos = before.offset + container.HEADER_SIZE + len(before.payload) + 28
            expected_file[chk_pos : chk_pos + 4] = after.trailer[28:32]
        changed_payload_bytes[idx] = sum(a != b for a, b in zip(before.payload, after.payload))

    if result != bytes(expected_file):
        raise ValueError("encoded container differs from exact expected lane changes")
    if digest(result) != description["result_sha256"]:
        raise ValueError("output SHA-256 does not match the verified build description")
    return result, changed_payload_bytes


def write_candidate(folder: Path, image: bytes) -> Path:
    """Write ``image`` as ``DCOLYMP/E0689999.BIN`` under ``folder`` and verify read-back."""
    path = folder / CARD_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    output = path.open("xb")
    try:
        with output:
            output.write(image)
            output.flush()
            os.fsync(output.fileno())
        if path.read_bytes() != image:
            raise ValueError("read-back differs from built firmware")
    except (OSError, ValueError):
        if path.exists():
            path.unlink()
        raise
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stock",
        required=True,
        type=Path,
        help="path to stock Olympus E-P1 1.4 firmware OLY_E_068_1402_0000_0000.BIN",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=HERE / "build",
        help="output directory (writes DCOLYMP/E0689999.BIN inside it; default: ./build)",
    )
    args = parser.parse_args()
    try:
        description = json.loads((HERE / "build.json").read_text(encoding="utf-8"))
        image, counts = build(description, args.stock.read_bytes())
        path = write_candidate(args.output, image)
    except (OSError, ValueError, container.ContainerError) as error:
        parser.exit(1, f"build failed: {error}\n")
    print(f"EXPERIMENTAL FIRMWARE READY: {path}")
    print(f"Version display : BODY {description['display_version']} (IBIS disabled + 6 Film Simulations)")
    print(f"Output SHA-256  : {digest(image)}")
    print(
        f"Modified bytes  : Block 0 = {counts[0]} B, Block 1 = {counts[1]} B, "
        f"Block 2 = {counts[2]} B, Block 3 = {counts[3]} B"
    )


if __name__ == "__main__":
    main()
