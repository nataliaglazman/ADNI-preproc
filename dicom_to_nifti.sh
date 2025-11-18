#!/bin/bash
set -e

# Output base directory
OUT_DIR="../ADNI_nifti"
mkdir -p "$OUT_DIR"

# Loop over each person folder (e.g., person1/)
for person_dir in */ ; do
    person="${person_dir%/}"

    # Create t1 and t2 subfolders for this person
    mkdir -p "$OUT_DIR/$person/t1"
    mkdir -p "$OUT_DIR/$person/t2"

    pushd "$person_dir" >/dev/null

    # Loop over each sequence directory inside the person folder
    for d in */ ; do
        d="${d%/}"

        # Skip calibration directories
        if [[ "$d" == *calibration* ]] || [[ "$d" == *Calibration* ]]; then
            continue
        fi

        # Decide whether sequence is T1 (MPRAGE) or T2
        if [[ "$d" == *MPRAGE* ]] || [[ "$d" == *MP-RAGE* ]] || [[ "$d" == *SPGR* ]]; then
            # T1
            dcm2niix -f "${person}_%p_%s" -o "../$OUT_DIR/$person/t1" "$d"
        else
            # T2 or other
            dcm2niix -f "${person}_%p_%s" -o "../$OUT_DIR/$person/t2" "$d"
        fi
    done

    popd >/dev/null
done
