import glob

for filepath in glob.glob('*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if '<a class="mono" href="index.html">Home</a>' in content:
        if '<a class="mono" href="about.html">About</a>' not in content:
            content = content.replace('<a class="mono" href="index.html">Home</a>', '<a class="mono" href="index.html">Home</a>\n      <a class="mono" href="about.html">About</a>')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
                print(f"Updated header in {filepath}")
