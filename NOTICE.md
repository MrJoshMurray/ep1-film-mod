# Provenance and Licences

The [MIT licence](LICENSE) covers the Python build scripts, macOS helper script, automated tests, custom table
parameters, and documentation in this repository.

## Upstream Credits

- `container.py` is adapted from [EPM2Mod](https://github.com/cfu288/EPM2Mod) (`cli/src/epm2mod/container.py` at commit
  `1a491e2a341a667bee605d041252389e422f36c3`), MIT licence, Copyright (c) 2026 Christopher Fu.
- The E-P1 no-IBIS startup offset (`0x2b8fe`) and body version display marker offset (`0x1dc652`) originate from
  [ep1-no-ibis-mod](https://github.com/MrJoshMurray/ep1-no-ibis-mod), MIT licence, Copyright (c) 2026 MrJoshMurray.

## Not Covered by the MIT Licence

- **Photographs and collage:** The photographs and six-filter collage in [`images/art-filters/`](images/art-filters/) are
  © 2026 MrJoshMurray, all rights reserved. They are excluded from this project's MIT licence. No permission is granted
  to reuse, copy, distribute, or modify these photographs or collage.
- **Olympus firmware:** **No Olympus firmware binary or stock lookup-table bytes are included in this repository.**
  Users supply their own copy of `OLY_E_068_1402_0000_0000.BIN`. Input verification uses SHA-256 digests (`expect_sha256`
  and `context_checks` in `build.json`), and any stock base curves reused by a slot are copied locally from the user's
  own firmware file at build time.
- **Trademarks and non-affiliation:** This project is unofficial and is not affiliated with, endorsed by, or connected
  with Olympus Corporation, OM Digital Solutions, Leica Camera AG, Eastman Kodak Company, CineStill Film, Tiffen, or
  any other trademark owner. Any camera, film, filter, or preset names mentioned in documentation or short 7–13
  character camera menu labels are descriptive style references only; no third-party LUT or `.cube` files are included.
