import os, glob, re

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'mailto:support@stacklycloud.com' in content:
        # We look for the exact line in the footer:
        # <li><a href="mailto:support@stacklycloud.com">support@stacklycloud.com</a></li>
        # and replace it with:
        # <li>Mail ID: <a href="mailto:support@stacklycloud.com">support@stacklycloud.com</a></li>
        
        new_content = content.replace(
            '<li><a href="mailto:support@stacklycloud.com">support@stacklycloud.com</a></li>',
            '<li>Mail ID: <a href="mailto:support@stacklycloud.com">support@stacklycloud.com</a></li>'
        )
        
        if new_content != content:
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f'Updated {f}')
