# TestMaskVerif.py - VERSION CORRIGÉE
import cv2, os, numpy as np

mask_dir = r"C:\Users\IFTA\Desktop\svolsdf\exps_mvs\scan200\mask"

print("=" * 80)
print(f"Looking for masks in: {mask_dir}")
print(f"Folder exists: {os.path.exists(mask_dir)}")
print("=" * 80)

if not os.path.exists(mask_dir):
    print("ERROR: Folder not found! Check the path.")
    exit()

print("ANALYZING MASKS FOR SCAN200")
print("=" * 80)

photo_ratios, geo_ratios, final_ratios = [], [], []

files = sorted(os.listdir(mask_dir))
print(f"Found {len(files)} files\n")

for fname in files:
    fpath = os.path.join(mask_dir, fname)
    if not fname.endswith(".png"):
        continue
    
    mask = cv2.imread(fpath, 0)
    if mask is None:
        continue
    
    ratio = mask.mean() / 255.0
    
    if "_photo.png" in fname:
        photo_ratios.append(ratio)
        print(f"[PHOTO] {fname}: {ratio*100:6.2f}%")
    elif "_geo.png" in fname:
        geo_ratios.append(ratio)
        print(f"[GEO  ] {fname}: {ratio*100:6.2f}%")
    elif "_final.png" in fname:
        final_ratios.append(ratio)
        print(f"[FINAL] {fname}: {ratio*100:6.2f}%")

print("\n" + "=" * 80)
print("STATISTICS")
print("=" * 80)

if photo_ratios:
    print(f"\nPHOTO_MASK: {np.mean(photo_ratios)*100:.2f}% (min:{np.min(photo_ratios)*100:.2f}%, max:{np.max(photo_ratios)*100:.2f}%)")
else:
    print("\nPHOTO_MASK: NO FILES FOUND")

if geo_ratios:
    print(f"GEO_MASK:   {np.mean(geo_ratios)*100:.2f}% (min:{np.min(geo_ratios)*100:.2f}%, max:{np.max(geo_ratios)*100:.2f}%)")
else:
    print("GEO_MASK:   NO FILES FOUND")

if final_ratios:
    print(f"FINAL_MASK: {np.mean(final_ratios)*100:.2f}% (min:{np.min(final_ratios)*100:.2f}%, max:{np.max(final_ratios)*100:.2f}%)")
else:
    print("FINAL_MASK: NO FILES FOUND")

# Bottleneck
if photo_ratios and geo_ratios:
    avg_photo, avg_geo = np.mean(photo_ratios), np.mean(geo_ratios)
    print(f"\n→ BOTTLENECK: {'PHOTO_MASK' if avg_photo < avg_geo else 'GEO_MASK'}")
