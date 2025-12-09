# import numpy as np

# cam = np.load("data_s_volsdf/DTU/eval_mask/scan200/cameras.npz")

# scale_0 = cam['scale_mat_0']
# scale_10 = cam['scale_mat_10']
# scale_57 = cam['scale_mat_57']

# print("scale_mat_0:\n", scale_0)
# print("\nscale_mat_10:\n", scale_10)
# print("\nscale_mat_57:\n", scale_57)

# print("\nSont-elles identiques?")
# print("0 == 10?", np.allclose(scale_0, scale_10))
# print("0 == 57?", np.allclose(scale_0, scale_57))

import numpy as np

cam = np.load("data_s_volsdf/DTU/eval_mask/scan200/cameras.npz")

# Extraire quelques poses
world_mat_0 = cam['world_mat_0']
world_mat_1 = cam['world_mat_1']

# Extraire les positions de caméra (dernière colonne de la partie de translation)
pos_0 = world_mat_0[:3, 3]
pos_1 = world_mat_1[:3, 3]

# Distance entre les deux caméras
dist = np.linalg.norm(pos_0 - pos_1)

print(f"Position caméra 0: {pos_0}")
print(f"Position caméra 1: {pos_1}")
print(f"Distance entre cam 0 et cam 1: {dist}")

# Vérifier la scale_mat
scale_mat = cam['scale_mat_0']
scale = scale_mat[0, 0]
print(f"\nScale de la scene: {scale}")
print(f"Distance / Scale: {dist / scale}")

