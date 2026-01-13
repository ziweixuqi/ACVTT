import os
import nibabel as nib
import numpy as np

data_dir = '/root/autodl-tmp/ACVTT_run/datasets/RPLHRCT/unzipped'
out_dir = '/root/autodl-tmp/ACVTT_run/datasets/RPLHRCT-npy'
mode_list = sorted(os.listdir(data_dir))

for mode in mode_list:
    mode_path = os.path.join(data_dir, mode, mode)
    if not os.path.exists(mode_path):
        continue
    thickness_list = sorted(os.listdir(mode_path))
    for thickness in thickness_list:
        thickness_path = os.path.join(mode_path, thickness)
        for root, dirs, files in os.walk(thickness_path):
            for file in files:
                if file.endswith('.nii') or file.endswith('.nii.gz'):
                    img_path = os.path.join(root, file)
                    print(f"Checking: {img_path}")
                    img = nib.load(img_path)
                    img_data = img.get_fdata()
                    affine = img.affine
                    spacing = [affine[0, 0], affine[1, 1], affine[2, 2]]
                    affine_down = affine.copy()
                    affine_down[2, 2] = 5.
                    os.makedirs(os.path.join(out_dir, mode, thickness), exist_ok=True)
                    out_name = file.replace('.nii.gz', '').replace('.nii', '')
                    np.save(os.path.join(out_dir, mode, thickness, out_name), img_data.astype(np.float16))
                # nib.save(nib.Nifti1Image(img_data.astype(np.float32), affine=affine_down),
                #          os.path.join(out_dir, mode, thickness, case))

print('done')