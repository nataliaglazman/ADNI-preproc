# #!/bin/bash
# set -e

# # Output base directory
# OUT_DIR="../../ADNI_nifti"
# # mkdir -p "$OUT_DIR"

# # Loop over each person folder (e.g., person1/)
# for person_dir in */ ; do
#     person="${person_dir%/}"

#     # Create t1 and t2 subfolders for this person
#     # mkdir -p "$OUT_DIR/$person/t1"
#     # mkdir -p "$OUT_DIR/$person/t2"

#     pushd "$person_dir" >/dev/null

#     # Loop over each sequence directory inside the person folder
#     for d in */ ; do
#         d="${d%/}"

#         # # Skip calibration directories
#         # if [[ "$d" == *calibration* ]] || [[ "$d" == *Calibration* ]]; then
#         #     continue
#         # fi

#         # Decide whether sequence is T1 (MPRAGE) or T2
#         # if [[ "$d" == *MPRAGE* ]] || [[ "$d" == *MP-RAGE* ]] || [[ "$d" == *SPGR* ]]; then
#         #     # T1
#         #     dcm2niix -f "${person}_%p_%s" -o "../$OUT_DIR/$person/t1" "$d"
#         # else
#         #     # T2 or other
#         printf "Processing: %s/%s\n" "$person" "$d"
#         # check if output file already exists
#         existing_files=(../"$OUT_DIR"/"$person"/t2/"${person}"_*"$d"*.nii*)
#         if [ -e "${existing_files[0]}" ]; then
#             echo "⊘ Skipped (exists): $person/$d -> T2"
#             continue
#         fi

#         dcm2niix -f "${person}_%p_%s" -o "../$OUT_DIR/$person/t2" "$d"

#         # fi
#     done

#     popd >/dev/null
# done


#!/bin/bash
set -euo pipefail

OUT_DIR="/data/natalia/ADNI_nifti"

for person_dir in */ ; do
    person="${person_dir%/}"

    mkdir -p "$OUT_DIR/$person/t1" "$OUT_DIR/$person/t2"

    pushd "$person_dir" >/dev/null

    for d in */ ; do
        d="${d%/}"
        d_lower=$(echo "$d" | tr '[:upper:]' '[:lower:]')

        # Skip calibration / non-imaging folders
        if [[ "$d_lower" == *calibration* ]] || [[ "$d_lower" == *localizer* ]]; then
            continue
        fi

        printf "Processing: %s/%s\n" "$person" "$d"

        # Decide modality
        if [[ "$d_lower" == *mprage* ]] || [[ "$d_lower" == *mp-rage* ]] || [[ "$d_lower" == *spgr* ]]; then
            modality="t1"
        else
            modality="t2"
        fi

        out_dir="$OUT_DIR/$person/$modality"

        # Sequence-level skip (NOT whole-modality skip)
        shopt -s nullglob
        existing_files=("$out_dir/${person}_"*"$d"*".nii"*)
        shopt -u nullglob

        if (( ${#existing_files[@]} > 0 )); then
            echo "⊘ Skipped (exists): $person/$d -> ${modality^^}"
            continue
        fi

        dcm2niix \
            -f "${person}_%d_%t_%s" \
            -o "$out_dir" \
            "$d"

    done

    popd >/dev/null
done
