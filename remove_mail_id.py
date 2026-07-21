import os, glob

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'Mail ID: <a href="mailto:support@stacklycloud.com">' in content:
        new_content = content.replace(
            'Mail ID: <a href="mailto:support@stacklycloud.com">',
            '<a href="mailto:support@stacklycloud.com">'
        )
        
        if new_content != content:
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f'Reverted {f}')
