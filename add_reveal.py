import glob
import re

for filepath in glob.glob('*.html'):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Add reveal to auth-card
    content = re.sub(r'(class="[^"]*auth-card)(?![^"]*reveal)', r'\1 reveal', content)
    
    # Add reveal to section-head
    content = re.sub(r'(class="[^"]*section-head)(?![^"]*reveal)', r'\1 reveal', content)
    
    # Add reveal to contact-grid
    content = re.sub(r'(class="[^"]*contact-grid)(?![^"]*reveal)', r'\1 reveal', content)
    
    # Add reveal to team-member (if they don't have it)
    content = re.sub(r'(class="[^"]*team-member)(?![^"]*reveal)', r'\1 reveal', content)
    
    # Add reveal to service-card
    content = re.sub(r'(class="[^"]*service-card)(?![^"]*reveal)', r'\1 reveal', content)
    
    # Add reveal to work-card
    content = re.sub(r'(class="[^"]*work-card)(?![^"]*reveal)', r'\1 reveal', content)

    # Add reveal to the main content in 404 page
    content = re.sub(r'(class="[^"]*error-shell)(?![^"]*reveal)', r'\1 reveal', content)
    
    # Add reveal to hero sections if they aren't animated.
    # Usually they might have hero-animate. If not, maybe just leave them or add reveal.
    # We will add it to the first <section> wrap if not already animated.
    
    if content != original_content:
        # Check if the page has the IntersectionObserver script!
        # login, signup, 404 might not have the JS!
        if '<script>' not in content or 'IntersectionObserver' not in content:
            # We must append the script to the bottom before </body>
            script = """<script>
  const els = document.querySelectorAll('.reveal');
  const io = new IntersectionObserver((entries)=>{
    entries.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);} });
  },{threshold:0.15});
  els.forEach(el=>io.observe(el));
</script>
"""
            content = content.replace('</body>', script + '</body>')
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Added reveal animations to {filepath}")
