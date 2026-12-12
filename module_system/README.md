# GangsOfSinCity — Decompiled Module System (Python 3 / Warband 1.174)

This directory contains a lossless, buildable **Mount & Blade: Warband 1.174 Module System** (Python 3) decompiled from the compiled `.txt` files of *GangsOfSinCity*, ready for iteration and further development.

## Layout

- `module_*.py` (25 core modules plus `module_info.py`, `module_constants.py`, `module_variables.py`, `module_info_pages.py`, and `module_postfx.py`):
  - Preserves all 499 original global variable names and ordering in `module_variables.py` (`reserved_variables`) for save-game compatibility.
  - Restores all 545 quick strings (`"@..."`), 888 dialog states, symbolic entity IDs (`trp_*`, `itm_*`, `fac_*`, `scn_*`, `script_*`, `mnu_*`, `p_*`, `pt_*`, `qst_*`, etc.), and auto-indented `try_begin`/`else_try`/`try_end` blocks.
- `header_*.py` & `process_*.py`: Python 3–compatible Warband 1.174 standard headers and compiler scripts.
- `ID_*.py`: Generated symbol index tables for each module.
- `build_module.sh`: POSIX shell build script for Linux and macOS.

## Building

```bash
# Build directly into the mod root directory (updates *.txt in ../)
./module_system/build_module.sh

# Or build into an isolated test directory without modifying tracked *.txt files
MB_EXPORT_DIR=/tmp/gosc_build/ ./module_system/build_module.sh
```

After building, run the static validator from the repository root:

```bash
python3 tools/validate_mod.py
```

## Notes

- The original mod was compiled with M&B 1.011 (`itemsfile v2`, `troopsfile v1`, `soundsfile v2`, `dialogsfile v1`). Rebuilding from this directory automatically upgrades those 4 files to standard Warband 1.174 formats (`v3`/`v2`/`v3`/`v2`), while all other 22 `.txt` files match the originals token-for-token.
- Three legacy dangling dialog output states in `module_dialogs.py` (`member_wilderness_talk`, `member_inn_talk`, and `sell_prisoner_outlaws_finished`) have been redirected to `close_window` so `build_module.sh` completes with zero errors.
