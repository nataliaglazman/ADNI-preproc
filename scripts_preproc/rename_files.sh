#!/bin/bash

# Recursively find files containing parentheses in their names
find . -type f \( -name "*(*" -o -name "*)*" \) | while read -r file; do
    # Build the new filename with parentheses removed
    newname=$(echo "$file" | tr -d '()')

    # Create the directory path if needed and rename
    mv -v -- "$file" "$newname"
done
