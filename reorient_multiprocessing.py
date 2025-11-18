#!/usr/bin/env python3
"""
Parallel NIfTI reorientation script using multiprocessing.
Reorients NIfTI files to RAS orientation while preserving directory structure.
"""

import os
import nibabel as nib
from pathlib import Path
from multiprocessing import Pool, cpu_count
import sys

def process_nifti_file(args):
    """
    Reorient a single NIfTI file to RAS orientation.
    
    Args:
        args: Tuple of (file_path, relative_path, output_base_dir)
    
    Returns:
        Status message string
    """
    file_path, relative_path, output_base_dir = args
    
    try:
        # Create output path maintaining directory structure
        output_file_path = output_base_dir / relative_path
        
        # Check if output file already exists
        if output_file_path.exists():
            return f"⊘ Skipped (exists): {relative_path}"
        
        # Ensure output directory exists
        output_file_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Load the NIfTI file
        img = nib.load(file_path)
        
        # Reorient to RAS (canonical orientation)
        img_ras = nib.as_closest_canonical(img)
        
        # Save with _RAS suffix
        base_name = output_file_path.stem
        if base_name.endswith('.nii'):
            base_name = base_name[:-4]
        
        output_path = output_file_path.parent / f"{base_name}_RAS.nii.gz"
        nib.save(img_ras, output_path)
        
        return f"✓ Processed: {relative_path}"
    
    except Exception as e:
        return f"✗ Error processing {relative_path}: {str(e)}"

def find_nifti_files(input_dir):
    """
    Recursively find all NIfTI files in the input directory.
    
    Args:
        input_dir: Path to input directory
    
    Returns:
        List of tuples (absolute_path, relative_path)
    """
    input_path = Path(input_dir)
    nifti_files = []
    
    # Find all .nii and .nii.gz files
    for ext in ['*.nii', '*.nii.gz']:
        for file_path in input_path.rglob(ext):
            # Skip files that are already RAS oriented
            if '_RAS' in file_path.stem:
                continue
            
            relative_path = file_path.relative_to(input_path)
            nifti_files.append((file_path, relative_path))
    
    return nifti_files

def main():
    """Main function to orchestrate parallel reorientation."""
    
    # Configuration
    input_dir = Path('../ADNI_nifti')
    output_dir = Path('../ADNI_nifti_reorient')
    
    # Check if input directory exists
    if not input_dir.exists():
        print(f"Error: Input directory '{input_dir}' does not exist!", file=sys.stderr)
        sys.exit(1)
    
    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("Scanning for NIfTI files...")
    nifti_files = find_nifti_files(input_dir)
    
    if not nifti_files:
        print("No NIfTI files found to process!", file=sys.stderr)
        sys.exit(1)
    
    print(f"Found {len(nifti_files)} NIfTI files")
    print(f"Using {cpu_count()} CPU cores")
    print(f"Output directory: {output_dir}\n")
    
    # Prepare arguments for multiprocessing
    process_args = [(file_path, rel_path, output_dir) 
                    for file_path, rel_path in nifti_files]
    
    # Process in parallel
    with Pool(processes=cpu_count()) as pool:
        results = pool.map(process_nifti_file, process_args)
    
    # Print results
    print("\n" + "="*60)
    print("PROCESSING SUMMARY")
    print("="*60)
    
    success_count = 0
    error_count = 0
    skipped_count = 0
    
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