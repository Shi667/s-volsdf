import numpy as np

# Charger les deux fichiers
cam_dtu = np.load("data_s_volsdf/DTU/eval_mask/scan106/cameras.npz")
cam_car = np.load("data_s_volsdf/DTU/eval_mask/scan200/cameras.npz")

print("=== DTU scan106 (qui marche) ===")
print("world_mat_0:\n", cam_dtu['world_mat_0'])
print("\nscale_mat_0:\n", cam_dtu['scale_mat_0'])

print("\n" + "="*50)
print("=== Voiture scan200 ===")
print("world_mat_0:\n", cam_car['world_mat_0'])
print("\nscale_mat_0:\n", cam_car['scale_mat_0'])

# Vérifier aussi si camera_mat existe
print("\n=== Clés présentes ===")
print("DTU keys sample:", [k for k in cam_dtu.files if '0' in k])
print("Car keys sample:", [k for k in cam_car.files if '0' in k])
