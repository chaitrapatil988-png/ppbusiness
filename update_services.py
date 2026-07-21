import re

with open('services.html', 'r', encoding='utf-8') as f:
    content = f.read()

new_html = """  <section id="core-services" style="padding: 100px 0;">
    <div class="wrap">
      
      <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(320px, 1fr)); gap:40px;">
        
        <!-- SERVICE 1 -->
        <div class="service-card reveal" style="background:var(--paper-dark); border:1px solid var(--line); display:flex; flex-direction:column; height:100%; transition:transform 0.3s ease, border-color 0.3s ease;">
          <img src="assets/images/service_ops.webp" alt="Operating Model" style="width:100%; aspect-ratio:16/9; object-fit:cover; border-bottom:1px solid var(--line);">
          <div style="padding:32px; display:flex; flex-direction:column; flex:1;">
            <div class="mono" style="font-size:12px; color:var(--brass); margin-bottom:12px; text-transform:uppercase; letter-spacing:0.1em;">Core Offering 01</div>
            <h3 style="font-size:24px; margin-bottom:16px;">Operating Model Redesign</h3>
            <p style="color:var(--slate); font-size:14.5px; margin-bottom:24px; line-height:1.6;">The organizational chart is not the operating model. We redesign how work actually moves through your business—identifying bottlenecks, restructuring team handoffs, and clarifying decision rights.</p>
            <ul style="list-style:none; padding-left:0; display:grid; gap:12px; margin-top:auto;">
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Process & Handoff Mapping</span>
              </li>
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Decision Rights Clarification</span>
              </li>
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>KPI Alignment & Incentives</span>
              </li>
            </ul>
          </div>
        </div>

        <!-- SERVICE 2 -->
        <div class="service-card reveal" style="background:var(--paper-dark); border:1px solid var(--line); display:flex; flex-direction:column; height:100%; transition:transform 0.3s ease, border-color 0.3s ease; transition-delay:0.1s;">
          <img src="assets/images/service_growth.webp" alt="Growth Strategy" style="width:100%; aspect-ratio:16/9; object-fit:cover; border-bottom:1px solid var(--line);">
          <div style="padding:32px; display:flex; flex-direction:column; flex:1;">
            <div class="mono" style="font-size:12px; color:var(--brass); margin-bottom:12px; text-transform:uppercase; letter-spacing:0.1em;">Core Offering 02</div>
            <h3 style="font-size:24px; margin-bottom:16px;">Growth Strategy</h3>
            <p style="color:var(--slate); font-size:14.5px; margin-bottom:24px; line-height:1.6;">We don't do market-sizing slides. Our growth strategies are grounded strictly in unit economics, focusing on product-market fit expansion, channel optimization, and structural pricing advantages.</p>
            <ul style="list-style:none; padding-left:0; display:grid; gap:12px; margin-top:auto;">
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Unit Economics Deep-Dive</span>
              </li>
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Pricing Model Restructuring</span>
              </li>
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Channel Partner Optimization</span>
              </li>
            </ul>
          </div>
        </div>

        <!-- SERVICE 3 -->
        <div class="service-card reveal" style="background:var(--paper-dark); border:1px solid var(--line); display:flex; flex-direction:column; height:100%; transition:transform 0.3s ease, border-color 0.3s ease; transition-delay:0.2s;">
          <img src="assets/images/service_supply.webp" alt="Supply Chain Optimization" style="width:100%; aspect-ratio:16/9; object-fit:cover; border-bottom:1px solid var(--line);">
          <div style="padding:32px; display:flex; flex-direction:column; flex:1;">
            <div class="mono" style="font-size:12px; color:var(--brass); margin-bottom:12px; text-transform:uppercase; letter-spacing:0.1em;">Core Offering 03</div>
            <h3 style="font-size:24px; margin-bottom:16px;">Supply Chain Optimization</h3>
            <p style="color:var(--slate); font-size:14.5px; margin-bottom:24px; line-height:1.6;">We untangle fragmented supply chains and vendor networks. By redesigning logistics routing and tightening vendor SLAs, we consistently reduce COGS and improve on-time delivery rates.</p>
            <ul style="list-style:none; padding-left:0; display:grid; gap:12px; margin-top:auto;">
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Logistics Network Redesign</span>
              </li>
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Vendor Consolidation & SLAs</span>
              </li>
              <li style="display:flex; align-items:flex-start; gap:10px; font-size:14px; color:var(--ink);">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--brass)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0; margin-top:2px;"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Inventory Flow Optimization</span>
              </li>
            </ul>
          </div>
        </div>

      </div>

    </div>
  </section>

  <!-- SECONDARY SERVICES GRID -->"""

# Find the content to replace
start_idx = content.find('  <section id="core-services"')
end_idx = content.find('  <!-- SECONDARY SERVICES GRID -->')

if start_idx != -1 and end_idx != -1:
    content = content[:start_idx] + new_html + content[end_idx + len('  <!-- SECONDARY SERVICES GRID -->'):]
    with open('services.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated services.html")
else:
    print("Could not find section boundaries.")
