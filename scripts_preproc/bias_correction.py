import os
from multiprocessing import Pool
from pathlib import Path
import subprocess

FAST_BIN = "/home/ng24/fsl/bin/fast"   # adjust if needed

INPUT_ROOT = Path("ADNI_registered")
OUTPUT_ROOT = Path("ADNI_bias_corrected")

# Set environment so FAST works
os.environ["FSLDIR"] = "/home/ng24/fsl"
os.environ["PATH"] = f"{os.environ['FSLDIR']}/bin:" + os.environ["PATH"]
os.environ["FSLOUTPUTTYPE"] = "NIFTI_GZ"


def get_modality(infile: Path):
    """
    Determine modality based on directory name.
    Returns 1 for T1, 2 for T2, otherwise None.
    """
    parts = [p.lower() for p in infile.parts]
    if "t1" in parts:
        return 1
    if "t2" in parts:
        return 2
    return None


def process_image(infile):
    infile = Path(infile)

    modality = get_modality(infile)
    if modality is None:
        print(f"Skipping {infile}: could not detect T1/T2")
        return
    
    if 'FLAIR' not in infile.name.upper():
        print(f"Skipping {infile}: not a FLAIR image")
        return

    # Mirror input to output directory
    outfile = Path(str(infile).replace(str(INPUT_ROOT), str(OUTPUT_ROOT)))
    outfile.parent.mkdir(parents=True, exist_ok=True)

     # --- NEW: Skip if output already exists ---
    if outfile.exists() and 'FLAIR' in outfile.name.upper():
        print(f"Skipping {infile}: output already exists -> {outfile}")
        return

    # Remove .nii.gz → get prefix for FAST output
    out_prefix = outfile.with_suffix("")     # remove .gz
    out_prefix = out_prefix.with_suffix("")  # remove .nii

    # FAST command
    cmd = [
        FAST_BIN,
        "-B",
        "-t", str(modality),
        "-o", str(out_prefix),  # prefix ONLY
        str(infile),
    ]

    print("\nRunning FAST:")
    print(" ".join(cmd))

    # Run FAST
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"FAST failed for {infile}: {e}")
        return

    # FAST creates PREFIX_restore.nii.gz → move to final output name
    restored = out_prefix.parent / f"{out_prefix.name}_restore.nii.gz"

    if restored.exists():
        restored.rename(outfile)
        print(f"Saved bias-corrected: {outfile}")
    else:
        print(f"WARNING: FAST output missing for: {infile}")

    # Delete extra FAST artifacts (keeping final file only)
    for f in out_prefix.parent.glob(f"{out_prefix.name}*"):
        if f != outfile:
            try:
                f.unlink()
            except Exception:
                pass


def main():
    nii_files = [str(p) for p in INPUT_ROOT.rglob("*.nii.gz")]
    print(f"Found {len(nii_files)} images")

    with Pool(processes=8) as pool:
        pool.map(process_image, nii_files)


if __name__ == "__main__":
    main()
