#!/usr/bin/env python3
"""Automated safety and integrity checks for the E-P1 BODY 1.9 Film Simulation + no-IBIS builder."""

from __future__ import annotations

import copy
import json
import os
import struct
import tempfile
import unittest
from pathlib import Path

import build
import container

HERE = Path(__file__).resolve().parent


def _find_stock() -> Path | None:
    env_path = os.environ.get("EP1_STOCK")
    if env_path and Path(env_path).is_file():
        return Path(env_path)
    local_bin = HERE / "OLY_E_068_1402_0000_0000.BIN"
    if local_bin.is_file():
        return local_bin
    return None


class BuildSafetyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.description = json.loads((HERE / "build.json").read_text(encoding="utf-8"))

    def test_all_six_film_slots_and_labels_are_well_formed(self) -> None:
        patches = {p["id"]: p for p in self.description["patches"]}
        self.assertEqual(len(patches), 37)
        self.assertEqual(len(self.description["context_checks"]), 4)
        self.assertEqual(patches["disable_ibis_startup"]["new_hex"], "00")
        self.assertEqual(patches["firmware_version_marker_1_9"]["new_hex"], "2c3900")

        for curve_id in (
            "everything_stage2_y_curve",
            "orange_teal_stage2_y_curve",
            "leica_m_stage2_y_curve",
            "promist_stage2_y_curve",
            "trix400_still_pass2_curve",
            "trix400_liveview_movie_curve",
            "cine800_stage2_y_curve",
        ):
            raw = bytes.fromhex(patches[curve_id]["new_hex"])
            build._check_curve_monotonic_10bit(raw, curve_id)

        expected_labels = {
            "osd_label_leica_m":         ("LEICA M", 20),
            "osd_label_promist":         ("PRO-MIST", 26),
            "osd_label_orange_and_teal": ("ORANGE & TEAL", 38),
            "osd_label_everything":      ("EVERYTHING", 26),
            "osd_label_trix400":         ("TRI-X 400", 28),
            "osd_label_cine800":         ("CINE 800", 22),
        }
        for patch_id, (text, slot_len) in expected_labels.items():
            raw = bytes.fromhex(patches[patch_id]["new_hex"])
            self.assertEqual(len(raw), slot_len)
            char_len, flag = struct.unpack_from("<2H", raw, 0)
            self.assertEqual((char_len, flag), (len(text), 1))
            decoded = raw[4 : 4 + char_len * 2].decode("utf-16le")
            self.assertEqual(decoded, text)
            self.assertTrue(all(b == 0 for b in raw[4 + char_len * 2 :]))

    def test_container_roundtrip_on_synthetic_block(self) -> None:
        payload = bytes((i * 7) & 0xFF for i in range(64))
        header = bytearray(32)
        header[0:4] = b"OE\x06\x80"
        struct.pack_into("<I", header, 8, 0x40060000)
        struct.pack_into("<I", header, 12, len(payload))
        struct.pack_into("<H", header, 20, 0x0100)
        trailer = bytearray(32)
        trailer[:28] = header[:28]
        synth = container.Container((container.Block(0, bytes(header), bytes(trailer), payload, False),), b"OM\x06\x80")
        raw = container.serialize(synth)
        reparsed = container.parse(raw)
        self.assertTrue(reparsed.checksums_ok)
        self.assertEqual(reparsed.blocks[0].payload, payload)

    def test_rejects_wrong_stock_bytes(self) -> None:
        with self.assertRaisesRegex(ValueError, "stock SHA-256"):
            build.build(self.description, b"not-a-firmware")

    def test_full_build_when_stock_available(self) -> None:
        stock_path = _find_stock()
        if stock_path is None:
            self.skipTest("Set EP1_STOCK or place OLY_E_068_1402_0000_0000.BIN next to test_build.py")
        stock = stock_path.read_bytes()
        result, counts = build.build(self.description, stock)
        self.assertEqual(build.digest(result), self.description["result_sha256"])
        self.assertEqual((counts[0], counts[1], counts[2], counts[3]), (3404, 59, 0, 0))

        bad_desc = copy.deepcopy(self.description)
        bad_desc["patches"][0]["expect_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "do not match expected SHA-256"):
            build.build(bad_desc, stock)

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            written = build.write_candidate(out_dir, result)
            self.assertEqual(written.read_bytes(), result)
            with self.assertRaises(FileExistsError):
                build.write_candidate(out_dir, result)


if __name__ == "__main__":
    unittest.main()
