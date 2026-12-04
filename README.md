# Olympus PEN E-P1 Complete 6-Slot Film Pack + No-IBIS Mod (`BODY 1.9`)

> [!CAUTION]
> **Experimental, unofficial firmware. Use entirely at your own risk.**
> There is **no established unbricking / recovery procedure** for an Olympus PEN E-P1 if a firmware flash is
> interrupted or fails. Olympus and OM Digital Solutions did not create or endorse this modification. Always use a
> **100% fully charged BLS-1 battery** and do not touch the power button, battery door, or SD card door until the
> card-access lamp switches from solid red to steady blinking.

## What's Refined in `BODY 1.9`

- **Gentler `PRO-MIST` (`ART 2`):** Reduces the internal diffusion blend from stock `41.4%` (`150/106`) down to
  **`14.8%`** (`218/38` across Live View, Movie, Still JPEG, and `RAW DATA EDIT`) so fine textures and eyelashes stay
  crisp while bright lights retain a subtle **1/8 Black Pro-Mist** halation bloom.
- **Gentler `CINE 800` Vignette (`ART 6`):** Reshapes the 64-step radial vignette lookup table (`0x6f2f7b60`) from
  pitch-black pinhole corners (`1/1024`) to a natural **~0.6-stop fast-cinema-prime falloff** (`676/1024` at the
  extreme corners, wide-open `1024` center).
- **Version Marker:** `MENU` → Setup Menu → `FIRMWARE` displays **`BODY 1.9`**.

## All 6 `ART` Dial Slots in `BODY 1.9`

| `ART` Slot | Stock Filter | `BODY 1.9` Film Mode | Hardware Character & Look |
|---:|---|---|---|
| **ART 1** | `POP ART` | **`LEICA M`** | Pure, grain-free monochrome with yellow-orange optical filter (`[102, 128, 26]`), deep blacks & silver highlight roll-off |
| **ART 2** | `SOFT FOCUS` | **`PRO-MIST`** | Subtle `14.8%` 1/8 Black Pro-Mist highlight bloom + warm Portra tones & anchored shadows |
| **ART 3** | `PALE&LIGHT COLOR` | **`ORANGE & TEAL`** | Architecture & automotive grade: warm amber tint, petrol-teal blues, muted foliage greens & crisp blacks |
| **ART 4** | `LIGHT TONE` | **`EVERYTHING`** | Everyday & portrait LUT: vibrant warm reds/skin/tan, muted sage greens & soft sky blues, clean neutral whites |
| **ART 5** | `GRAINY FILM` | **`TRI-X 400`** | Classic 35mm street reportage B&W: pairs the hardware film-grain overlay with open Zone II–III shadows & smooth highlights |
| **ART 6** | `PIN HOLE` | **`CINE 800`** | CineStill 800T night/vintage cinema stock: cool tungsten cyan-teal balance, glowing reds & subtle ~0.6-stop lens vignette |

## Build on macOS

1. Unzip the builder archive so you have this repository folder on your Mac.
2. Place your **original stock `1.4` file `OLY_E_068_1402_0000_0000.BIN`** (SHA-256
   `5d132d8482714294a8157f3dc857a93550fdd9a3c3e2cb42714daf4c2dcbe654`) into this repository folder.
   *(Always build from the stock `1.4` file, not from an earlier modded `E0689999.BIN`.)*
3. Run **`Build_EP1_Film_Mod.command`** and unblock it in macOS **Privacy & Security** the first time:
   - Double-click **`Build_EP1_Film_Mod.command`**. macOS will show a *"Not Opened"* security prompt because the helper
     script is unsigned — click **Done** (do **not** click *Move to Bin*).
   - Open **System Settings** → **Privacy & Security** and scroll down to the **Security** section.
   - Next to the message saying `"Build_EP1_Film_Mod.command" was blocked to protect your Mac`, click **Open Anyway**,
     confirm **Open Anyway**, and enter your Mac password or Touch ID.
   - If Terminal asks for permission to access files in your `Downloads` or `Desktop` folder, click **Allow**.
   - *(Alternative without using the `.command` helper: open Terminal inside this folder and run
     `python3 build.py --stock OLY_E_068_1402_0000_0000.BIN` directly.)*
4. Confirm `build/DCOLYMP/E0689999.BIN` is created with SHA-256:
   `ae427ef75497b505d158776287158160cdd5627e62d74b075f5dbc20148b96f3`

## Install on Your E-P1

1. Charge your BLS-1 battery to **100%** and format your SD card inside the camera (`MENU` → `CARD SETUP` → `FORMAT`).
2. Copy the `DCOLYMP` folder from `build/` to the root of the SD card (`DCOLYMP/E0689999.BIN`) and eject the card cleanly.
3. With the camera **OFF**, insert the SD card, hold **`OK`**, switch the camera **ON**, then release **`OK`**.
4. Leave the camera untouched while the back red lamp stays solid. On the tested camera, an incremental `BODY 1.9`
   flash took **roughly 37 seconds** before the solid red lamp switched to blinking (a first-time flash straight from
   stock `1.4` may take longer if unchanged blocks are skipped on incremental updates). Regardless of elapsed time,
   **only switch OFF once the red lamp blinks steadily (~twice per second)**.
5. Remove `DCOLYMP` from the card, power on, and verify `MENU` → Setup Menu → `FIRMWARE` shows **`BODY 1.9`**.

## Repository Documentation

- [TruePic IV Image Pipeline & Table Reference](docs/dev/ep1-truepic-iv-architecture.md) — runtime addresses, hardware
  color-wheel axis order, and table formats verified during E-P1 film research.
- [Camera Test Log (2026-12-04)](docs/camera-log/2026-12-04-ep1-film-v1.6-to-v1.9.md) — hardware flash records from
  `BODY 1.6` through `BODY 1.9`, including observed flash timing (~37s incremental).
- [Provenance & Licences](NOTICE.md) and [MIT Licence](LICENSE).
