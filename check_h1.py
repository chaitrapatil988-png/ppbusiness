import glob
import re

for filepath in glob.glob('*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', content, flags=re.DOTALL)
    print(f"--- {filepath} ---")
    for idx, h1 in enumerate(h1s):
        # strip tags for easier reading
        h1_text = re.sub(r'<[^>]+>', '', h1).strip()
        print(f"H1: {h1_text}")
