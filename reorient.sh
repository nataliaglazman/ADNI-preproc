for f in *.nii; do
    out="${f%.nii}_reorient.nii"
    fslreorient2std "$f" "$out"
done