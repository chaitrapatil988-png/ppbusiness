import glob

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'Start with a diagnostic, not a pitch' in content:
        # Check if it needs padding
        if 'style="text-align:center; padding: 120px 0;"' not in content:
            content = content.replace('style="text-align:center;"', 'style="text-align:center; padding: 120px 0;"')
        # Check if it needs the arrow
        if 'Book a Diagnostic Call &rarr;' not in content:
            content = content.replace('Book a Diagnostic Call</a>', 'Book a Diagnostic Call &rarr;</a>')
            
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f'Updated {f}')
