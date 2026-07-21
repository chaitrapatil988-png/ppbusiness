import os, glob, re

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # We want to replace the inserted block with the empty div
    pattern = r'<div class="footer-middle" style="padding: 40px 0; border-top: 1px solid var\(--line\); border-bottom: 1px solid var\(--line\); margin: 40px 0; display: flex; flex-direction: column; align-items: center; text-align: center;">.*?</div>'
    
    if re.search(pattern, content, flags=re.DOTALL):
        new_content = re.sub(pattern, '<div class="footer-middle">\n      \n    </div>', content, flags=re.DOTALL)
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Removed from {f}")
