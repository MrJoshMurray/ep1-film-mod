#!/bin/bash
set -euo pipefail

cd "$(dirname "$0")"
echo "=================================================================="
echo "  Olympus PEN E-P1 Film Simulation + No-IBIS Builder (BODY 1.9)"
echo "=================================================================="
echo ""

STOCK_FILE=""
if [ -f "./OLY_E_068_1402_0000_0000.BIN" ]; then
    STOCK_FILE="./OLY_E_068_1402_0000_0000.BIN"
elif [ -f "$HOME/Downloads/OLY_E_068_1402_0000_0000.BIN" ]; then
    STOCK_FILE="$HOME/Downloads/OLY_E_068_1402_0000_0000.BIN"
fi

if [ -z "$STOCK_FILE" ]; then
    echo "ERROR: Could not find OLY_E_068_1402_0000.BIN."
    echo "Please copy OLY_E_068_1402_0000_0000.BIN into this folder:"
    echo "  $(pwd)"
    echo "(Make sure it is unzipped first so it ends in .BIN, not .zip!)"
    echo ""
    read -r -p "Press Return to close..." _
    exit 1
fi

echo "Found stock firmware: $STOCK_FILE"
echo "Running automated safety & checksum self-tests..."
EP1_STOCK="$STOCK_FILE" python3 test_build.py -v

if [ -f "./build/DCOLYMP/E0689999.BIN" ]; then
    echo ""
    echo "NOTE: ./build/DCOLYMP/E0689999.BIN already exists (not overwritten)."
    shasum -a 256 "./build/DCOLYMP/E0689999.BIN"
else
    echo ""
    echo "Building verified firmware image..."
    python3 build.py --stock "$STOCK_FILE"
fi

# Clean any macOS AppleDouble files inside ./build just in case
find ./build -name "._*" -delete 2>/dev/null || true

echo ""
echo "=================================================================="
echo "  SUCCESS! Your SD card update file is ready at:"
echo "  $(pwd)/build/DCOLYMP/E0689999.BIN"
echo "=================================================================="
echo "Next steps:"
echo "  1. Fully charge your E-P1 battery (100%)."
echo "  2. Format your SD card inside the E-P1 camera first."
echo "  3. Copy the entire DCOLYMP folder from ./build/ onto the top"
echo "     level of your SD card (so DCOLYMP/E0689999.BIN is on the card)."
echo "  4. Safely eject the SD card from macOS, insert it in the E-P1"
echo "     (camera OFF), hold OK, turn the camera ON, then release OK."
echo "  5. Leave the camera completely alone while the back lamp stays"
echo "     solid (~37s observed on an incremental flash, or longer from"
echo "     stock 1.4). Only switch OFF once the red lamp blinks steadily"
echo "     (~twice per second)!"
echo "=================================================================="
read -r -p "Press Return to close..." _
