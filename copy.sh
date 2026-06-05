#!/usr/bin/env bash


REMOTE_DIR="/nfs/home/nglazman/runs/"
LOCAL_DIR="/Users/nataliaglazman/Desktop/PhD/work/crl/runs_new/"

# -----------------------

mkdir -p "$LOCAL_DIR"

ssh aicheadnode "find '${REMOTE_DIR}' -type f -name '*.tfevents*'" | while read -r remote_file; do
    echo "Copying: $remote_file"
    scp "aicheadnode:$remote_file" "$LOCAL_DIR/"
done
