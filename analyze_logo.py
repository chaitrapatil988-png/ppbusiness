from PIL import Image

try:
    img = Image.open('assets/images/stackly_logo.webp')
    img = img.convert('RGBA')
    width, height = img.size
    
    # Get a set of all unique non-transparent colors
    colors = set()
    for y in range(height):
        for x in range(width):
            r, g, b, a = img.getpixel((x, y))
            if a > 50:  # Ignore mostly transparent pixels
                colors.add((r, g, b))
                
    print(f"Size: {width}x{height}")
    print(f"Unique non-transparent colors count: {len(colors)}")
    # print a few sample colors
    sample = list(colors)[:10]
    print("Sample colors (R,G,B):", sample)
except Exception as e:
    print("Error:", e)
