# InspectColmap.py - VERSION CORRIGÉE
import numpy as np
import os

cameras_path = r"C:\Users\IFTA\Desktop\svolsdf\data_s_volsdf\DTU\eval_mask\scan200\cameras.npz"

print("=" * 80)
print("INSPECTING CAMERAS.NPZ")
print("=" * 80)

if not os.path.exists(cameras_path):
    print(f"ERROR: File not found at {cameras_path}")
    exit()

data = np.load(cameras_path)

print(f"\nAll keys ({len(data.keys())} total):")
all_keys = sorted(list(data.keys()))
for k in all_keys[:20]:
    print(f"  {k}")

# Analyser quelques matrices de caméra
print("\n" + "=" * 80)
print("ANALYZING CAMERA MATRICES (First 3)")
print("=" * 80)

for i in range(min(3, 58)):
    world_key = f"world_mat_{i}"
    scale_key = f"scale_mat_{i}"
    camera_key = f"camera_mat_{i}"
    
    if world_key in data:
        mat = data[world_key]
        print(f"\n{world_key}:")
        print(f"  Shape: {mat.shape}")
        print(f"  Content:\n{mat}")
        
    if scale_key in data:
        mat = data[scale_key]
        print(f"\n{scale_key}:")
        print(f"  Shape: {mat.shape}")
        print(f"  Content:\n{mat}")
        
    if camera_key in data:
        mat = data[camera_key]
        print(f"\n{camera_key}:")
        print(f"  Shape: {mat.shape}")
        print(f"  Intrinsic K:\n{mat[:3, :3]}")
        fx, fy = mat[0, 0], mat[1, 1]
        cx, cy = mat[0, 2], mat[1, 2]
        print(f"  fx={fx:.2f}, fy={fy:.2f}, cx={cx:.2f}, cy={cy:.2f}")

# Vérifier tous les scale_mat
print("\n" + "=" * 80)
print("SCALE MATRICES (NORMALIZATION) - ALL")
print("=" * 80)

scale_mats = {k: data[k] for k in data.keys() if 'scale_mat_' in k and 'inv' not in k}
print(f"\nNumber of scale_mat: {len(scale_mats)}")

for i, (key, mat) in enumerate(sorted(scale_mats.items())[:5]):
    print(f"\n{key}:")
    print(mat)
    if mat.shape == (4, 4):
        scale = np.linalg.norm(mat[:3, :3])
        translation = np.linalg.norm(mat[:3, 3])
        print(f"  Scale norm: {scale:.6f}")
        print(f"  Translation norm: {translation:.6f}")

# Statistiques des scale_mat
print("\n" + "=" * 80)
print("STATISTICS")
print("=" * 80)

scale_norms = []
trans_norms = []
for key, mat in scale_mats.items():
    if mat.shape == (4, 4):
        scale_norms.append(np.linalg.norm(mat[:3, :3]))
        trans_norms.append(np.linalg.norm(mat[:3, 3]))

if scale_norms:
    print(f"\nScale matrix norms:")
    print(f"  Mean: {np.mean(scale_norms):.6f}")
    print(f"  Min: {np.min(scale_norms):.6f}")
    print(f"  Max: {np.max(scale_norms):.6f}")
    print(f"  Std: {np.std(scale_norms):.6f}")

if trans_norms:
    print(f"\nTranslation norms:")
    print(f"  Mean: {np.mean(trans_norms):.6f}")
    print(f"  Min: {np.min(trans_norms):.6f}")
    print(f"  Max: {np.max(trans_norms):.6f}")
    print(f"  Std: {np.std(trans_norms):.6f}")

print("\n" + "=" * 80)
