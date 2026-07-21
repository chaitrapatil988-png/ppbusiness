import os, glob, re

subscribe_html = '''    <div class="footer-middle" style="padding: 40px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); margin: 40px 0; display: flex; flex-direction: column; align-items: center; text-align: center;">
      <h4 class="mono" style="color:var(--brass); letter-spacing:0.1em; text-transform:uppercase; margin-bottom: 12px;">Subscribe to Insights</h4>
      <p style="color:var(--slate); font-size: 14px; margin-bottom: 20px;">Get the latest operational strategies and blueprints delivered to your inbox.</p>
      <form style="display: flex; gap: 8px; max-width: 400px; width: 100%; justify-content: center;" onsubmit="event.preventDefault();">
        <input type="email" placeholder="Email address" required style="flex: 1; padding: 12px 16px; border: 1px solid var(--line); background: transparent; color: var(--paper); border-radius: 4px; outline: none; font-family: inherit;">
        <button type="submit" class="btn btn-brass" style="padding: 12px 24px; border-radius: 4px; border: none; cursor: pointer; font-weight: 600;">Subscribe</button>
      </form>
    </div>'''

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # We want to replace <div class="footer-middle">...</div> with the new HTML.
    pattern = r'<div class="footer-middle">[\s\n]*</div>'
    if re.search(pattern, content):
        new_content = re.sub(pattern, subscribe_html, content)
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Updated {f}")
