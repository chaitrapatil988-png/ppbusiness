import glob
import re

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'Book a Diagnostic Call' in content:
        # Update any link that has the text "Book a Diagnostic Call" to point to 404.html
        # E.g., <a href="diagnostic.html" class="btn">Book a Diagnostic Call</a>
        new_content = re.sub(
            r'<a[^>]*href="[^"]*"[^>]*>Book a Diagnostic Call</a>',
            lambda m: re.sub(r'href="[^"]*"', 'href="404.html"', m.group(0)),
            content
        )
        if new_content != content:
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f"Updated {f}")
