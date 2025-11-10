#!/bin/bash

# Define prefixes
PREFIX1="MP-RAGE"
PREFIX2="Axial"

# Define destination folders
DEST1="/Users/nataliaglazman/Desktop/PhD/work/mri_preproc/ADNI/T1"
DEST2="/Users/nataliaglazman/Desktop/PhD/work/mri_preproc/ADNI/T2"

# Create destination folders if they don't exist
mkdir -p "$DEST1"
mkdir -p "$DEST2"

# Move files matching the first prefix
echo "Moving files starting with '$PREFIX1' to $DEST1 ..."
mv ${PREFIX1}* "$DEST1" 2>/dev/null

# Move files matching the second prefix
echo "Moving files starting with '$PREFIX2' to $DEST2 ..."
mv ${PREFIX2}* "$DEST2" 2>/dev/null

echo "✅ Done."
