# FixCameras.py
import numpy as np
import os
from scipy.spatial.transform import Rotation

cameras_path = r"C:\Users\IFTA\Desktop\svolsdf\data_s_volsdf\DTU\eval_mask\scan200\cameras.npz"
output_path = r"C:\Users\IFTA\Desktop\svolsdf\data_s_volsdf\DTU\eval_mask\scan200\cameras_fixed.npz"

print("Loading original cameras.npz...")
data = np.load(cameras_path)

# Créer un nouveau dictionnaire
new_data = {}

# Pour chaque caméra, créer une scale_mat INDIVIDUELLE
for i in range(58):
    world_key = f"world_mat_{i}"
    world_mat = data[world_key]
    
    # Extraire la position de la caméra (dernière colonne)
    cam_pos = world_mat[:3, 3]
    
    # Calculer la distance à l'origine (utile pour la normalisation)
    dist_to_origin = np.linalg.norm(cam_pos)
    
    print(f"Camera {i}: position={cam_pos}, distance to origin={dist_to_origin:.4f}")
    
    # Créer une scale_mat UNIQUE par caméra
    # Basée sur la position de la caméra
    scale = 1.0 / max(1.0, dist_to_origin / 10.0)  # Normaliser par la distance
    
    scale_mat = np.eye(4, dtype=np.float32)
    scale_mat[0, 0] = scale
    scale_mat[1, 1] = scale
    scale_mat[2, 2] = scale
    scale_mat[:3, 3] = -cam_pos * scale  # Centrer par la position normalisée
    
    # Copier toutes les clés
    new_data[f"world_mat_{i}"] = data[world_key]
    new_data[f"world_mat_inv_{i}"] = data[f"world_mat_inv_{i}"]
    new_data[f"scale_mat_{i}"] = scale_mat
    new_data[f"scale_mat_inv_{i}"] = np.linalg.inv(scale_mat)
    new_data[f"camera_mat_{i}"] = data[f"camera_mat_{i}"]
    new_data[f"camera_mat_inv_{i}"] = data[f"camera_mat_inv_{i}"]

# Sauvegarder le nouveau fichier
np.savez(output_path, **new_data)
print(f"\n✓ Fixed cameras saved to: {output_path}")

# Vérifier les nouvelles scale_mat
print("\nVerifying new scale_mat...")
new_data_loaded = np.load(output_path)
scale_norms = []
for i in range(58):
    mat = new_data_loaded[f"scale_mat_{i}"]
    scale_norms.append(np.linalg.norm(mat[:3, :3]))

print(f"New scale norms:")
print(f"  Mean: {np.mean(scale_norms):.6f}")
print(f"  Min: {np.min(scale_norms):.6f}")
print(f"  Max: {np.max(scale_norms):.6f}")
print(f"  Std: {np.std(scale_norms):.6f}")
