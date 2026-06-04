import os
import json

def find_accelerated_json(root_dir):
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            if filename.lower().endswith(".json"):
                file_path = os.path.join(dirpath, filename)

                # Step 1: Check if file contains "accelerated" (case-independent)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        text = f.read()
                except Exception as e:
                    print(f"Could not read file {file_path}: {e}")
                    continue

                if "accelerated" not in text.lower():
                    continue  # Skip files without the keyword

                # Step 2: If "accelerated" found, parse JSON
                try:
                    data = json.loads(text)
                except json.JSONDecodeError:
                    print(f"Invalid JSON file: {file_path}")
                    continue

                # Step 3: Extract relevant fields if present
                in_plane = data.get("ParallelReductionFactorInPlane")
                out_plane = data.get("ParallelReductionFactorOutOfPlane")

                print("\n--- MATCH FOUND ---")
                print(f"File: {file_path}")

                if in_plane is not None:
                    print(f"  ParallelReductionFactorInPlane: {in_plane}")
                else:
                    print("  ParallelReductionFactorInPlane: NOT FOUND")

                if out_plane is not None:
                    print(f"  ParallelReductionFactorOutOfPlane: {out_plane}")
                else:
                    print("  ParallelReductionFactorOutOfPlane: NOT FOUND")

                print("-------------------")


# Example usage:
find_accelerated_json('/data/natalia/ADNI_nifti')
