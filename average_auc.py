import os
import re
import numpy as np
import csv
from datetime import datetime
from collections import defaultdict
from tensorboard.backend.event_processing import event_accumulator

BASE_DIR = "/Users/nataliaglazman/Desktop/PhD/projects/crl"

# === CHANGE THESE TAGS IF NEEDED ===
METRIC_TAGS = {
    # "auc": "val/auc",
    # "accuracy": "val/accuracy",     # or val/balanced_accuracy / val/macro_accuracy
    "f1": "val/f1/macro avg",                 # ideally macro-F1
    "f1 AD": "val/f1/AD",
    "f1 CN": "val/f1/CN",
    "prauc": "val/pr_auc",
    "balanced_accuracy": "val/balanced_accuracy"
}

FOLD_REGEX = re.compile(r"_fold_\d+")


def strip_fold(name):
    """Remove '_fold_X' from folder name."""
    return FOLD_REGEX.sub("", name)


def find_event_folder(folder):
    """Find the folder containing event files. Returns the folder path if events exist."""
    for root, _, files in os.walk(folder):
        for f in files:
            if f.startswith("events.out.tfevents"):
                return root  # Return the folder containing event files
    return None


def extract_average_scalar(event_folder, tag, last_n=50):
    """
    Extract the average of the last `last_n` scalar values for a tag.
    Uses the folder path so EventAccumulator automatically combines multiple event files.
    Raises ValueError if there are fewer than `last_n` recorded steps.
    """
    ea = event_accumulator.EventAccumulator(
        event_folder,
        size_guidance={"scalars": 0}
    )
    ea.Reload()

    if tag not in ea.Tags()["scalars"]:
        raise ValueError(f"Tag '{tag}' not found")

    values = [e.value for e in ea.Scalars(tag)]

    if len(values) < last_n:
        raise ValueError(f"Expected at least {last_n} steps, got {len(values)}")

    last_values = values[:last_n]
    return np.mean(last_values)


def extract_best_epoch(event_folder, tag):
    """
    Extract the best (highest) epoch and value for a tag.
    Returns (best_epoch, best_value) tuple.
    """
    ea = event_accumulator.EventAccumulator(
        event_folder,
        size_guidance={"scalars": 0}
    )
    ea.Reload()

    if tag not in ea.Tags()["scalars"]:
        raise ValueError(f"Tag '{tag}' not found")

    scalars = ea.Scalars(tag)
    if not scalars:
        raise ValueError(f"No values for tag '{tag}'")

    best_idx = np.argmax([e.value for e in scalars])
    best_scalar = scalars[best_idx]
    return best_scalar.step, best_scalar.value


# group_name -> metric -> list of values (one per fold)
groups = defaultdict(lambda: defaultdict(list))

# collect per-folder rows for CSV output
per_fold_rows = []

# metric -> list of (folder, group, best_epoch, best_value)
best_epochs_by_metric = defaultdict(list)

for folder in sorted(os.listdir(BASE_DIR)):
    folder_path = os.path.join(BASE_DIR, folder)

    if not os.path.isdir(folder_path):
        continue

    event_folder = find_event_folder(folder_path)
    if not event_folder:
        continue

    group_name = strip_fold(folder)

    fold_metrics = {}
    for metric_name, tag in METRIC_TAGS.items():
        try:
            value = extract_average_scalar(event_folder, tag, last_n=90)
            groups[group_name][metric_name].append(value)
            fold_metrics[metric_name] = value
        except Exception:
            pass
        
        # Extract best epoch for this metric
        try:
            best_epoch, best_value = extract_best_epoch(event_folder, tag)
            best_epochs_by_metric[metric_name].append({
                "folder": folder,
                "group": group_name,
                "best_epoch": best_epoch,
                "best_value": best_value
            })
        except Exception:
            pass

    if fold_metrics:
        metrics_str = " | ".join(f"{k}: {v:.4f}" for k, v in fold_metrics.items())
        print(f"✔ {folder} → {group_name} | {metrics_str}")
        # build a per-folder row with metrics (missing metrics get empty string)
        row = {"group": group_name, "folder": folder}
        for m in METRIC_TAGS.keys():
            row[m] = f"{fold_metrics[m]:.6f}" if m in fold_metrics else ""
        per_fold_rows.append(row)
    else:
        # print(f"✔ Processed {folder} → {group_name} (no valid metrics)")
        continue


print("\n================ Grouped CV results ================")

for group, metrics in groups.items():
    print(group)
    for metric_name, values in metrics.items():
        values = np.array(values)
        n = len(values)
        mean = values.mean() if n > 0 else float('nan')
        std = values.std() if n > 0 else float('nan')
        print(
            f"  {metric_name:10s} | "
            f"folds = {n:2d} | "
            f"mean = {mean:.4f} | "
            f"std = {std:.4f}"
        )
    print("---------------------------------------------------")

# --- Write CSV outputs ---
try:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    per_fold_path = os.path.join(BASE_DIR, f"average_auc_per_fold_{timestamp}.csv")
    grouped_path = os.path.join(BASE_DIR, f"average_auc_grouped_{timestamp}.csv")

    # write per-fold CSV
    if per_fold_rows:
        fieldnames = ["group", "folder"] + list(METRIC_TAGS.keys())
        with open(per_fold_path, "w", newline="") as cf:
            writer = csv.DictWriter(cf, fieldnames=fieldnames)
            writer.writeheader()
            for r in per_fold_rows:
                writer.writerow(r)

    # write grouped CSV with metrics as columns (one row per group)
    with open(grouped_path, "w", newline="") as gf:
        # header: group, then for each metric -> metric_n, metric_mean, metric_std
        fieldnames = ["group"]
        for m in METRIC_TAGS.keys():
            safe = m.replace(" ", "_")
            fieldnames += [f"{safe}_n", f"{safe}_mean", f"{safe}_std"]

        writer = csv.DictWriter(gf, fieldnames=fieldnames)
        writer.writeheader()

        for group, metrics in groups.items():
            row = {"group": group}
            for m in METRIC_TAGS.keys():
                vals = np.array(metrics.get(m, []))
                n = len(vals)
                mean = vals.mean() if n > 0 else float('nan')
                std = vals.std() if n > 0 else float('nan')
                safe = m.replace(" ", "_")
                row[f"{safe}_n"] = n
                row[f"{safe}_mean"] = f"{mean:.6f}" if n > 0 else ""
                row[f"{safe}_std"] = f"{std:.6f}" if n > 0 else ""

            writer.writerow(row)

    print(f"\nWrote per-fold CSV: {per_fold_path}")
    print(f"Wrote grouped CSV: {grouped_path}")

    # Write best epoch CSV for each metric
    for metric_name, entries in best_epochs_by_metric.items():
        safe_metric = metric_name.replace(" ", "_").replace("/", "_")
        best_epoch_path = os.path.join(BASE_DIR, f"best_epoch_{safe_metric}_{timestamp}.csv")
        
        with open(best_epoch_path, "w", newline="") as bf:
            fieldnames = ["folder", "group", "best_epoch", "best_value"]
            writer = csv.DictWriter(bf, fieldnames=fieldnames)
            writer.writeheader()
            for entry in sorted(entries, key=lambda x: x["best_value"], reverse=True):
                writer.writerow({
                    "folder": entry["folder"],
                    "group": entry["group"],
                    "best_epoch": entry["best_epoch"],
                    "best_value": f"{entry['best_value']:.6f}"
                })
        print(f"Wrote best epoch CSV for {metric_name}: {best_epoch_path}")

except Exception as e:
    print(f"Failed to write CSVs: {e}")
