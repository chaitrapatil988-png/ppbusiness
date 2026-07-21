"""
Compress all WebP images in assets/images that are over 100 KB.
Uses binary search on quality to get as close to 100 KB as possible
while keeping the highest possible quality.
"""
import os
from PIL import Image

IMAGE_DIR = os.path.join("assets", "images")
MAX_BYTES = 100 * 1024   # 100 KB
TMP_FILE  = "__tmp_compress__.webp"

def compress_to_limit(src_path, max_bytes=MAX_BYTES):
    img = Image.open(src_path).convert("RGBA")
    lo, hi = 10, 90           # quality search range
    best_quality = lo
    best_data = None

    # Binary-search for highest quality that fits under max_bytes
    for _ in range(10):
        mid = (lo + hi) // 2
        img.save(TMP_FILE, "WEBP", quality=mid, method=6, lossless=False)
        size = os.path.getsize(TMP_FILE)
        if size <= max_bytes:
            best_quality = mid
            with open(TMP_FILE, "rb") as f:
                best_data = f.read()
            lo = mid + 1
        else:
            hi = mid - 1

    if best_data is None:
        # Even quality=10 is too large → scale down image
        scale = 0.85
        while best_data is None and scale > 0.3:
            w, h = img.size
            resized = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
            resized.save(TMP_FILE, "WEBP", quality=40, method=6, lossless=False)
            if os.path.getsize(TMP_FILE) <= max_bytes:
                with open(TMP_FILE, "rb") as f:
                    best_data = f.read()
            scale -= 0.1

    if os.path.exists(TMP_FILE):
        os.remove(TMP_FILE)

    return best_data, best_quality

def main():
    files = [f for f in os.listdir(IMAGE_DIR) if f.lower().endswith(".webp")]
    over_limit = [f for f in files if os.path.getsize(os.path.join(IMAGE_DIR, f)) > MAX_BYTES]

    if not over_limit:
        print("All images are already under 100 KB. Nothing to do.")
        return

    print(f"Found {len(over_limit)} image(s) over 100 KB. Compressing...\n")
    for fname in over_limit:
        path = os.path.join(IMAGE_DIR, fname)
        orig_kb = os.path.getsize(path) / 1024
        data, quality = compress_to_limit(path)
        if data:
            with open(path, "wb") as f:
                f.write(data)
            new_kb = os.path.getsize(path) / 1024
            print(f"  {fname}: {orig_kb:.1f} KB → {new_kb:.1f} KB  (quality={quality})")
        else:
            print(f"  {fname}: WARNING – could not compress below 100 KB")

    print("\nDone. Final sizes:")
    for fname in over_limit:
        path = os.path.join(IMAGE_DIR, fname)
        print(f"  {fname}: {os.path.getsize(path)/1024:.1f} KB")

if __name__ == "__main__":
    main()
