import os
import shutil
from itertools import combinations

def levenshtein(a, b):
    """Compute Levenshtein distance between two strings."""
    if len(a) < len(b):
        return levenshtein(b, a)

    if len(b) == 0:
        return len(a)

    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            insert = current[j - 1] + 1
            delete = previous[j] + 1
            substitute = previous[j - 1] + (ca != cb)
            current.append(min(insert, delete, substitute))
        previous = current

    return previous[-1]


def process_directory(root):
    for dirpath, _, filenames in os.walk(root):
        files = [f for f in filenames if os.path.isfile(os.path.join(dirpath, f))]
        if len(files) < 2:
            continue

        archive_dir = os.path.join("/data/natalia/archive")
        moved = set()

        for f1, f2 in combinations(files, 2):
            if f1 in moved or f2 in moved:
                continue

            if levenshtein(f1, f2) <= 2:
                shorter = f1 if len(f1) < len(f2) else f2
                src = os.path.join(dirpath, shorter)

                os.makedirs(archive_dir, exist_ok=True)
                dst = os.path.join(archive_dir, shorter)

                print(f"Matched: {f1}  <->  {f2}")
                print(f"  Moving: {shorter} → {archive_dir}\n")

                shutil.move(src, dst)
                moved.add(shorter)


if __name__ == "__main__":
    process_directory(".")
