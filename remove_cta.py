import glob
import re

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Remove the entire CTA section. It usually looks like:
    # <!-- CTA -->
    # <section class="cta"...>
    # ...
    # </section>
    
    new_content = re.sub(r'<!-- CTA -->\s*<section class="cta"[^>]*>[\s\S]*?</section>', '', content)
    
    if new_content != content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Removed CTA from {f}")
