import os
import shutil

ARCHIVE_DIR = "/data/natalia/archive/nonflair"

def undo_moves():
    for fname in os.listdir(ARCHIVE_DIR):
        src = os.path.join(ARCHIVE_DIR, fname)

        if not os.path.isfile(src):
            continue

        # Extract subject ID (assumes filename starts with it)
        subject_id = fname.split("_")[0] + "_" + fname.split("_")[1] + '_'+ fname.split('_')[2]

        # Reconstruct original directory
        original_dir = os.path.join(".", subject_id, "t2")
        dst = os.path.join(original_dir, fname)

        if not os.path.exists(original_dir):
            print(f"Skipping (missing directory): {original_dir}")
            continue

        print(f"Restoring: {src} → {dst}")
        shutil.move(src, dst)
        # print(f"DRY RUN: would move {src} → {dst}")





if __name__ == "__main__":
    undo_moves()