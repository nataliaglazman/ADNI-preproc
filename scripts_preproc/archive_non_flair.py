import os
import shutil

ARCHIVE_DIR = "/data/natalia/registered_images/archive"

def process_directories(root="."):
    count = 0

    # Ensure archive directory exists
    os.makedirs(ARCHIVE_DIR, exist_ok=True)

    for dirpath, dirnames, filenames in os.walk(root):
        # Skip the archive directory itself
        if os.path.abspath(dirpath).startswith(os.path.abspath(ARCHIVE_DIR)):
            continue

        # Only look in T2 directories
        if "t2" not in dirpath.lower():
            continue

        for filename in filenames:
            # Skip FLAIR files
            if "flair" in filename.lower():
                continue

            src = os.path.join(dirpath, filename)
            dst = os.path.join(ARCHIVE_DIR, filename)

            if not os.path.isfile(src):
                continue

            print(f"Moving NON-FLAIR: c{src} → {dst}")
            shutil.move(src, dst)
            count += 1

    print(f"Total NON-FLAIR files found: {count}")


if __name__ == "__main__":
    process_directories(".")
# 