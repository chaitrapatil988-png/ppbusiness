from PIL import Image

try:
    img = Image.open('assets/images/stackly_logo.webp')
    img = img.convert('RGBA')
    width, height = img.size
    
    # Crimson Red RGB
    target_r, target_g, target_b = 220, 38, 38
    
    pixels = img.load()
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            if a > 0:
                # If it's not fully transparent, make it crimson red and preserve alpha
                # (For anti-aliased edges, we just replace the color and keep the original alpha)
                pixels[x, y] = (target_r, target_g, target_b, a)
                
    img.save('assets/images/stackly_logo.webp', 'WEBP')
    print('Logo successfully colored to Crimson Red.')
except Exception as e:
    print('Error:', e)
