# Olympus PEN E-P1 (`0x1402`) TruePic IV Film Pipeline Reference

Technical findings established for stock firmware `OLY_E_068_1402_0000_0000.BIN`
(SHA-256 `5d132d8482714294a8157f3dc857a93550fdd9a3c3e2cb42714daf4c2dcbe654`, Block 0 inferred runtime base `0x6f191420`).
No Olympus binary data is reproduced here.

## 1. Two-Stage Tone Curve Pipeline

Hardware validation across 2,354 synthetic RAW patches (`Natural`, `POP ART`, `PALE&LIGHT COLOR`, and `LIGHT TONE`) and
live `BODY 1.6`–`1.9` camera captures established the order and domain of the two 256-entry 10-bit (`0..1023`) lookup
tables uploaded by `0x6f1f47fa`:

1. **White Balance & Linear `3x3` Color Matrix (`Q8`, row sum `= 256`):**
   - `PALE&LIGHT COLOR` (`71`/`80`) scales `(R, B)` white-balance gains via two `uint16` multipliers (`Q8`, `256 = 1.0x`)
     at `0x6f302988` (Block 0 offset `0x171568`); `PIN HOLE` (`73`/`82`) uses the adjacent pair at `0x6f30298c`
     (offset `0x17156c`) through `0x6f2028bc`–`0x6f202916`.
   - `POP ART` (`70`/`79`) multiplies the base `3x3` sensor matrix by the `int16[9]` `Q8` matrix at `0x6f302ab6`
     (offset `0x171696`, referenced at `0x6f1f9905` and `0x6f567f08`). Setting all three rows identically to
     `[102, 128, 26]` produces a pure monochrome yellow-orange optical filter response in hardware.
2. **Stage 1 — Per-Channel RGB Base Gamma Curve (`0x9b612800`, selected by `0x6f1fa30f`):**
   - Maps linear `12-bit` RGB (`0..4095`, indexed at `/ 16`) to `10-bit` gamma-encoded RGB (`0..1023`).
   - Natural uses `0x6f2f8774` (`context[41] = 1`, normal `ISO 200+` / `RAW DATA EDIT`) and `0x6f2f8374`
     (`context[41] = 0`, `ISO 100`). `PALE&LIGHT COLOR` uses `0x6f2fad74` / `0x6f2fa374`; `LIGHT TONE` uses
     `0x6f2faf74` / `0x6f2fa574`.
3. **6-Axis Pie-Wedge Color Wheel (`0x6f1fa141` / `0x6f1fa1a1` / `0x6f1fa201`):**
   - Operates in `(Cb, Cr)` chroma space between Stage 1 and Stage 2.
   - **Verified Hardware Axis Order (`int16[6]`):** **`[Red, Yellow, Blue, Green, Cyan, Magenta]`** (`RYBGCM`), where
     chroma gain per axis is `(global_sat / 256) * (1 + axis_sat / 128)` (`axis_sat = -128` zeroes chroma completely)
     and positive `axis_hue` steps rotate clockwise (`~-0.7 deg` per unit in `atan2(Cr, Cb)`).
   - Art Filter `(SAT, HUE)` table addresses in Block 0:
     - `SOFT FOCUS` (`69`/`78`, `c27 = 9`): `0x6f302d08` / `0x6f302d14`
     - `POP ART` (`70`/`79`, `c27 = 10`): `0x6f302d20` / `0x6f302d2c`
     - `PALE&LIGHT COLOR` (`71`/`80`, `c27 = 11`): `0x6f302d38` / `0x6f302d44`
     - `LIGHT TONE` (`72`/`81`, `c27 = 12`): `0x6f302d50` / `0x6f302d5c`
     - `PIN HOLE` (`73`/`82`, `c27 = 13`): `0x6f302d68` / `0x6f302d74`
4. **Stage 2 — Luminance (`Y`) Tone Curve (`0x9b610000`, selected by `0x6f1fa4c6`):**
   - Shapes luminance `Y` (`0..255 -> 0..1023`, divided by `4` to `8-bit` output) while preserving `(Cb, Cr)` from the
     color wheel.
   - Art Filter Stage-2 curves: `0x6f2fe374` (`SOFT FOCUS`), `0x6f2fe574` (`POP ART`), `0x6f2fe774`
     (`PALE&LIGHT COLOR`), `0x6f2fe974` (`LIGHT TONE`), `0x6f2feb74` (`PIN HOLE`), and `0x6f2ff374` / `0x6f2fed74`
     (`GRAINY FILM` Live View & post-grain Still pass).

## 2. Overlay Parameters (`SOFT FOCUS` & `PIN HOLE`)

- **`SOFT FOCUS` Diffusion Blend (`0x6f5666e1`):** Both Live View (`0x6f534a53`) and Still / `RAW DATA EDIT`
  (`0x6f56f878`) pass `(sharp_weight, blur_weight)` summing to `256` (stock `150, 106` = `41.4%` blur; `BODY 1.9` uses
  `218, 38` = `14.8%` subtle halation bloom).
- **`PIN HOLE` Radial Vignette (`0x6f1ed575` -> `0x6f2f7b60`):** Both Live View (`0x6f534c02`) and Still / `RAW DATA EDIT`
  (`0x6f56f9d9`) evaluate the 64-entry `uint16` radial gain table at `0x6f2f7b60` (`1024 = 1.0x` at center).

## 3. Block 1 (`OSD`) English String Format

- English menu captions in Block 1 (`kind 0x0101`) are indexed via 16-byte descriptors starting at `0x21f844` (Art
  Filters at `0x21fcb4`–`0x21fd04`).
- Each caption begins with a 4-byte header `<HH` `(char_count, 1)` followed by UTF-16LE characters and `0x0000`.
  Replacing captions in-place within their allocated byte spans updates the UI without shifting any string pointers.
