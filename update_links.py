with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We only want to change the buttons in the work cards.
old_btn = '<a href="results.html" class="btn btn-ghost" style="margin-top:20px; align-self:flex-start; padding:8px 16px; font-size:13px;">Read Case Study</a>'
new_btn = '<a href="404.html" class="btn btn-ghost" style="margin-top:20px; align-self:flex-start; padding:8px 16px; font-size:13px;">Read Case Study</a>'

new_content = content.replace(old_btn, new_btn)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
    
print("Updated links to 404.html")
