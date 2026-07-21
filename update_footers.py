import glob
import re

new_footer_links = '''      <div>
        <h4 class="mono" style="color:var(--brass); letter-spacing:0.1em; text-transform:uppercase;">The Firm</h4>
        <ul>
          <li><a href="index.html">Overview</a></li>
          <li><a href="services.html">Practice Areas</a></li>
          <li><a href="results.html">Case Studies</a></li>
          <li><a href="team.html">Leadership</a></li>
        </ul>
      </div>
      <div>
        <h4 class="mono" style="color:var(--brass); letter-spacing:0.1em; text-transform:uppercase;">Engage</h4>
        <ul>
          <li><a href="diagnostic.html">Book a Diagnostic</a></li>
          <li><a href="contact.html">General Inquiries</a></li>
        </ul>
      </div>
      <div>
        <h4 class="mono" style="color:var(--brass); letter-spacing:0.1em; text-transform:uppercase;">Client Portal</h4>
        <ul>
          <li><a href="login.html">Secure Log In</a></li>
          <li><a href="signup.html">New Client Setup</a></li>
        </ul>
      </div>'''

for filepath in glob.glob('*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We want to replace the 3 divs inside .footer-top after the first div.
    # The regex will match from <h4 class="mono">Firm</h4> up to the end of the 3rd div.
    pattern = r'(<div>\s*<h4 class="mono">Firm</h4>.*?</ul>\s*</div>\s*<div>\s*<h4 class="mono">Work</h4>.*?</ul>\s*</div>\s*<div>\s*<h4 class="mono">Account</h4>.*?</ul>\s*</div>)'
    
    if re.search(pattern, content, flags=re.DOTALL):
        new_content = re.sub(pattern, new_footer_links, content, flags=re.DOTALL)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")
