for dir in */; do
    echo "Entering $dir"
    cd "$dir" || continue  # skip if cannot enter

    # 👉 Put your command(s) here:
    dcm2niix -f "%d_%p_%s" -o ../nifti .

    cd ..  # go back to parent directory
done