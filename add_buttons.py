import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# The user wants to add a button to each card in the "Projects that moved the needle" section.
# These cards are in <div class="work-body">...</div>
# We will append the button right after the </p> inside each .work-body

button_html = '\n            <a href="results.html" class="btn btn-ghost" style="margin-top:20px; align-self:flex-start; padding:8px 16px; font-size:13px;">Read Case Study</a>'

new_content = re.sub(r'(<div class="work-body">[\s\S]*?</p>)', r'\1' + button_html, content)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
    
print("Added buttons to index.html")
