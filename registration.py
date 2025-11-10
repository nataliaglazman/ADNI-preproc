import logging
import os
import sys

sys.path.insert(1, os.path.abspath("."))

from helpers import register_images, resample_mask_with_transform
from nipype import Node, Workflow
from nipype.interfaces import niftyreg
from tqdm.auto import tqdm

from utilities import init_logger


def main():
    LOG_FILE = "logs/lesion_registration.log"
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
    LOGGER = init_logger(LOG_FILE)

    # Set the log level to ERROR
    logging.getLogger("nipype.workflow").setLevel(logging.ERROR)

    base_folder = "/Users/nataliaglazman/Desktop/PhD/work/mri_preproc/ADNI"
    # base_folder = "notebooks/xnat_processed"

    os.makedirs(f"{base_folder}/t2_reg", exist_ok=True)
    # os.makedirs(f"{base_folder}/bval_reg", exist_ok=True)
    # os.makedirs(f"{base_folder}/t2_reg_masks", exist_ok=True)

    # create a RegAladdin node
    reg_ald = Node(niftyreg.RegAladin(), name="reg_aladdin")

    resample = Node(niftyreg.RegResample(), name="resample")

    reg_ald.interface.terminal_output = "none"
    resample.interface.terminal_output = "none"

    # Create a workflow
    wf_ald = Workflow(name="registration")
    wf_ald.base_dir = os.path.abspath(base_folder)
    # Add the node to the workflow
    wf_ald.add_nodes([reg_ald])

    wf_res = Workflow(name="resample")
    wf_res.base_dir = os.path.abspath(base_folder)
    wf_res.add_nodes([resample])

    LOGGER.info("Workflow created")
    LOGGER.info("Starting registration")

    for label in tqdm(
        os.listdir(f"{base_folder}/t1"), total=len(os.listdir(f"{base_folder}/t1"))
    ):
        label = str(label).split(".")[0]
        print(f"Registering {label} t2 and bval to t1")

        t1_path = os.path.join(base_folder, "t1", f"{label}.nii.gz")
        t1_path = os.path.abspath(t1_path)
        t2_path = os.path.join(base_folder, "t2", f"{label}.nii.gz")
        t2_path = os.path.abspath(t2_path)
        # t2_mask_path = os.path.join(base_folder, "t2_masks", f"{label}.nii.gz")
        # t2_mask_reg_path = os.path.join(base_folder, "t2_reg_masks", f"{label}.nii.gz")

        affine_path = os.path.join(base_folder, "registration", "reg_aladdin", f"{label}_aff.txt")
        affine_path = os.path.abspath(affine_path)

        try:
            if os.path.exists(t2_path):
                ald_output_path = os.path.join(base_folder, "t2_reg", f"{label}.nii.gz")
                ald_output_path = os.path.abspath(ald_output_path)
                register_images(
                    wf_ald, wf_res, reg_ald, resample, affine_path, t1_path, t2_path, ald_output_path)
        except Exception as e:
            LOGGER.info(f"Error: {e}")
            LOGGER.info(f"Failed to register {label} t2")
            continue

    LOGGER.info("Registration complete")

if __name__ == "__main__":
    main()