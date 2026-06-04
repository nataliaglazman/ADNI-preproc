#!/bin/bash
# Skull-strip T1 NIfTI images using FSL BET
# Preserves directory structure from ADNI_registered into ADNI_stripped

BET="/home/ng24/fsl/bin/bet"
INPUT_DIR="/data/natalia/ADNI_registered"
OUTPUT_DIR="/data/natalia/ADNI_stripped"

# Check BET exists
if [ ! -f "$BET" ]; then
    echo "ERROR: BET not found at $BET"
    exit 1
fi

# Counters
total=0
success=0
failed=0

# Find all .nii.gz files under t1/ subdirectories
for nifti in "$INPUT_DIR"/*/t2/*.nii.gz; do
    # Skip if glob didn't match anything
    [ -e "$nifti" ] || continue

    total=$((total + 1))

    # Extract relative path: e.g. 035_S_6641/t1/035_S_6641_Accelerated_Sagittal_MPRAGE_2_RAS.nii.gz
    rel_path="${nifti#$INPUT_DIR/}"

    # Build output path (BET adds .nii.gz automatically, so strip the extension)
    filename=$(basename "$nifti" .nii.gz)
    dir_part=$(dirname "$rel_path")
    out_dir="$OUTPUT_DIR/$dir_part"
    out_path="$out_dir/${filename}_brain"

    # Create output directory
    mkdir -p "$out_dir"

    echo "[$total] Processing: $rel_path"
    "$BET" "$nifti" "$out_path" -f 0.5 -g 0

    if [ $? -eq 0 ]; then
        echo "  -> Saved to: $out_path.nii.gz"
        success=$((success + 1))
    else
        echo "  -> FAILED"
        failed=$((failed + 1))
    fi
done

echo ""
echo "Done. Total: $total | Success: $success | Failed: $failed"
