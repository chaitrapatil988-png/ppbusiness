import glob

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if 'View All Projects' in content:
        # We replace the specific link to the results page
        new_content = content.replace('<a href="results.html" class="btn btn-brass">View All Projects</a>', '<a href="404.html" class="btn btn-brass">View All Projects</a>')
        if new_content != content:
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f"Updated {f}")
