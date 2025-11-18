#!/bin/bash
set -e

mkdir -p nifti/t1 nifti/t2

for person_dir in */ ; do
    person_dir="${person_dir%/}"
    pushd "$person_dir" >/dev/null

    for d in */ ; do
        d="${d%/}"

        # Skip calibration dirs
        if [[ "$d" == *calibration* ]] || [[ "$d" == *Calibration* ]]; then
            continue
        fi

        # MPRAGE vs T2
        if [[ "$d" == *MPRAGE* ]] || [[ "$d" == *MP-RAGE* ]]; then
            dcm2niix -f "${person_dir}_%p_%s" -o ../nifti/t1 "$d"
        else
            dcm2niix -f "${person_dir}_%p_%s" -o ../nifti/t2 "$d"
        fi
    done

    popd >/dev/null
done
