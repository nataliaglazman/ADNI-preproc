#!/usr/bin/env python3
"""
Parallel DICOM to NIfTI converter using multiprocessing.
Converts DICOM files to NIfTI format for multiple subjects in parallel.
"""

import os
import subprocess
from pathlib import Path
from multiprocessing import Pool, cpu_count
from functools import partial
import sys
from typing import List
from glob import glob

def process_sequence(person, person_dir, out_dir, seq_dir):
    """
    Process a single sequence directory with dcm2niix.
    
    Args:
        person: Person identifier
        person_dir: Path to person's directory
        out_dir: Output base directory
        seq_dir: Sequence subdirectory name
    """
    seq_name = seq_dir
    
    # Skip calibration directories
    if 'calibration' in seq_name:
        return f"Skipped calibration: {person}/{seq_dir}"
    
    # Determine if T1 or T2
    if any(x in seq_name for x in ['MPRAGE', 'MP-RAGE', 'SPGR']):
        output_path = out_dir / person / 't1'
        modality = 'T1'
    else:
        output_path = out_dir / person / 't2'
        modality = 'T2'
    
    # Check if output files already exist
    existing_files = list(output_path.glob(f'{person}*.nii*'))
    if existing_files:
        return f"⊘ Skipped (exists): {person}/{seq_dir} -> {modality}"
    
    # Full path to sequence directory
    seq_path = person_dir / seq_dir
    
    # Run dcm2niix
    try:
        cmd = [
            'dcm2niix',
            '-f', f'{person}_%p_%s',
            '-o', str(output_path),
            str(seq_path)
        ]
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )
        
        return f"✓ {person}/{seq_dir} -> {modality}"
    
    except subprocess.CalledProcessError as e:
        return f"✗ Error processing {person}/{seq_dir}: {e.stderr}"
    except Exception as e:
        return f"✗ Error processing {person}/{seq_dir}: {str(e)}"

def process_person(person_dir_name, base_path, out_dir):
    """
    Process all sequences for a single person.
    
    Args:
        person_dir_name: Name of the person directory
        base_path: Base path containing person directories
        out_dir: Output base directory
    
    Returns:
        List of status messages
    """
    person_dir = base_path / person_dir_name
    person = person_dir_name
    
    # Create output directories
    (out_dir / person / 't1').mkdir(parents=True, exist_ok=True)
    (out_dir / person / 't2').mkdir(parents=True, exist_ok=True)
    
    results = []
    
    # Find all subdirectories (sequences)
    try:
        seq_dirs = [d.name for d in person_dir.iterdir() if d.is_dir()]
        
        for seq_dir in seq_dirs:
            result = process_sequence(person, person_dir, out_dir, seq_dir)
            results.append(result)
    
    except Exception as e:
        results.append(f"✗ Error processing person {person}: {str(e)}")
    
    return results

def main():
    """Main function to orchestrate parallel processing."""
    
    # Configuration
    base_path = Path('/data/natalia/ADNI_FLAIR/ADNI')  # Current directory
    out_dir = Path('data/natalia/ADNI_nifti')   # Output directory
    
    # Create output directory
    if not out_dir.exists():
        out_dir.mkdir(parents=True, exist_ok=True)
    
    # Find all person directories
    try:
        person_dirs = [d.name for d in base_path.iterdir() 
                      if d.is_dir() and not d.name.startswith('.')]
    except Exception as e:
        print(f"Error reading directories: {e}", file=sys.stderr)
        sys.exit(1)
    
    if not person_dirs:
        print("No person directories found!", file=sys.stderr)
        sys.exit(1)
    
    print(f"Found {len(person_dirs)} person directories")
    print(f"Using {cpu_count()} CPU cores\n")
    
    # Create partial function with fixed arguments
    process_func = partial(process_person, base_path=base_path, out_dir=out_dir)
    
    # Process in parallel
    with Pool(processes=cpu_count()) as pool:
        all_results = pool.map(process_func, person_dirs)
    
    # Print results
    print("\n" + "="*60)
    print("PROCESSING SUMMARY")
    print("="*60)
    
    success_count = 0
    error_count = 0
    skipped_count = 0
    
    for results in all_results:
        for result in results:
            print(result)
            if result.startswith('✓'):
                success_count += 1
            elif result.startswith('✗'):
                error_count += 1
            elif result.startswith('⊘'):
                skipped_count += 1
    
    print("="*60)
    print(f"Successful: {success_count} | Skipped: {skipped_count} | Errors: {error_count}")
    print("="*60)

if __name__ == '__main__':
    main()