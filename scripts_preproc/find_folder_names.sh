#!/bin/bash

# Directory to search (change this if needed)
TARGET_DIR="."

# Output file
OUTPUT_FILE="/home/ng24/mri_preproc/ADNI-preproc/pts_list.txt"

# Find all directories (excluding the target directory itself) and write to file
find "$TARGET_DIR" -mindepth 1 -maxdepth 1 -type d -printf "%f\n" > "$OUTPUT_FILE"

echo "Saved folder names to $OUTPUT_FILE"
