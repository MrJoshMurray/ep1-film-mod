# Olympus PEN E-P1 Complete 6-Slot Film Pack + No-IBIS Mod (`BODY 1.9`)

This unofficial firmware suppresses the E-P1's broken-IBIS warning and replaces all six stock ART filters with modern
film simulations. It does not repair image stabilization.

**Co-authors:** MrJoshMurray, GitHub Copilot, and Gemini.

> [!CAUTION]
> **Experimental, unofficial firmware. Use entirely at your own risk.**
> There is **no established unbricking / recovery procedure** for an Olympus PEN E-P1 if a firmware flash is
> interrupted or fails. Olympus and OM Digital Solutions did not create or endorse this modification. Always use a
> **100% fully charged BLS-1 battery** and do not touch the power button, battery door, or SD card door until the
> card-access lamp switches from solid red to steady blinking.

## All 6 `ART` Dial Slots in `BODY 1.9`

| `ART` Slot | Stock Filter | `BODY 1.9` Film Mode | Hardware Character & Look |
|---:|---|---|---|
| **ART 1** | `POP ART` | **`LEICA M`** | Pure, grain-free monochrome with yellow-orange optical filter (`[102, 128, 26]`), deep blacks & silver highlight roll-off |
| **ART 2** | `SOFT FOCUS` | **`PRO-MIST`** | Subtle `14.8%` 1/8 Black Pro-Mist highlight bloom + warm Portra tones & anchored shadows |
| **ART 3** | `PALE&LIGHT COLOR` | **`ORANGE & TEAL`** | Architecture & automotive grade: warm amber tint, petrol-teal blues, muted foliage greens & crisp blacks |
| **ART 4** | `LIGHT TONE` | **`EVERYTHING`** | Everyday & portrait LUT: vibrant warm reds/skin/tan, muted sage greens & soft sky blues, clean neutral whites — inspired by MicroFourNerds |
| **ART 5** | `GRAINY FILM` | **`TRI-X 400`** | Classic 35mm street reportage B&W: pairs the hardware film-grain overlay with open Zone II–III shadows & smooth highlights |
| **ART 6** | `PIN HOLE` | **`CINE 800`** | CineStill 800T night/vintage cinema stock: cool tungsten cyan-teal balance, glowing reds & subtle ~0.6-stop lens vignette |

## Art Filter Photo Examples

The following photographs show the looks, paired with the filter descriptions in ascending original filename order:
`PC040164.JPG`, then `PC040166.JPG` through `PC040171.JPG`.

> **Photo copyright:** These photographs and the six-filter collage are © 2026 MrJoshMurray, all rights reserved. They
> are excluded from this project's MIT licence. No permission is granted to reuse, copy, distribute, or modify them.

<p><a href="images/art-filters/art-filter-collage.png"><img src="images/art-filters/art-filter-collage.png" alt="Six-panel Olympus PEN E-P1 collage comparing LEICA M, PRO-MIST, ORANGE &amp; TEAL, EVERYTHING, TRI-X 400, and CINE 800" width="720"></a></p>

<table>
  <tr>
    <td valign="top" width="50%">
      <img src="images/art-filters/PC040164.JPG" alt="Standard color example: a framed blue-and-white sign against a brick wall" width="280">
      <p><strong>Standard</strong></p>
    </td>
    <td valign="top" width="50%">
      <img src="images/art-filters/PC040166.JPG" alt="LEICA M monochrome example: a framed sign and brick wall rendered in black and white" width="280">
      <p><strong>LEICA M</strong> — Pure, grain-free monochrome with yellow-orange optical filter, deep blacks &amp; silver highlight roll-off</p>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <img src="images/art-filters/PC040167.JPG" alt="PRO-MIST example: a warmly rendered framed blue-and-white sign against a brick wall" width="280">
      <p><strong>PRO-MIST</strong> — Subtle 14.8% 1/8 Black Pro-Mist highlight bloom + warm Portra tones &amp; anchored shadows</p>
    </td>
    <td valign="top" width="50%">
      <img src="images/art-filters/PC040168.JPG" alt="ORANGE &amp; TEAL example: a framed sign with petrol-teal blues and warm brick tones" width="280">
      <p><strong>ORANGE &amp; TEAL</strong> — Architecture &amp; automotive grade: warm amber tint, petrol-teal blues, muted foliage greens &amp; crisp blacks</p>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <img src="images/art-filters/PC040169.JPG" alt="EVERYTHING example: a framed sign with muted blue tones and warm brick" width="280">
      <p><strong>EVERYTHING</strong> — Everyday &amp; portrait LUT: vibrant warm reds/skin/tan, muted sage greens &amp; soft sky blues, clean neutral whites — inspired by MicroFourNerds</p>
    </td>
    <td valign="top" width="50%">
      <img src="images/art-filters/PC040170.JPG" alt="TRI-X 400 example: a grainy black-and-white street-style image of a framed sign and brick wall" width="280">
      <p><strong>TRI-X 400</strong> — Classic 35mm street reportage B&amp;W: pairs the hardware film-grain overlay with open Zone II–III shadows &amp; smooth highlights</p>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <img src="images/art-filters/PC040171.JPG" alt="CINE 800 example: a framed sign with a cool cyan-teal cast and subtle vignette" width="280">
      <p><strong>CINE 800</strong> — CineStill 800T night/vintage cinema stock: cool tungsten cyan-teal balance, glowing reds &amp; subtle ~0.6-stop lens vignette</p>
    </td>
    <td></td>
  </tr>
</table>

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

## What's Refined in `BODY 1.9`

- **Gentler `PRO-MIST` (`ART 2`):** Reduces the internal diffusion blend from stock `41.4%` (`150/106`) down to
  **`14.8%`** (`218/38` across Live View, Movie, Still JPEG, and `RAW DATA EDIT`) so fine textures and eyelashes stay
  crisp while bright lights retain a subtle **1/8 Black Pro-Mist** halation bloom.
- **Gentler `CINE 800` Vignette (`ART 6`):** Reshapes the 64-step radial vignette lookup table (`0x6f2f7b60`) from
  pitch-black pinhole corners (`1/1024`) to a natural **~0.6-stop fast-cinema-prime falloff** (`676/1024` at the
  extreme corners, wide-open `1024` center).
- **Version Marker:** `MENU` → Setup Menu → `FIRMWARE` displays **`BODY 1.9`**.

## Repository Documentation

- [TruePic IV Image Pipeline & Table Reference](docs/dev/ep1-truepic-iv-architecture.md) — runtime addresses, hardware
  color-wheel axis order, and table formats verified during E-P1 film research.
- [Camera Test Log (2026-12-04)](docs/camera-log/2026-12-04-ep1-film-v1.6-to-v1.9.md) — hardware flash records from
  `BODY 1.6` through `BODY 1.9`, including observed flash timing (~37s incremental).
- [Provenance & Licences](NOTICE.md) and [MIT Licence](LICENSE).
