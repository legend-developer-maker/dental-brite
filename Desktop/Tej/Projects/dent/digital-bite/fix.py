import os
import re

files = ['index.html', 'services.html', 'technology.html', 'facility.html', 'contact.html']

new_footer_contact = '''<ul class="footer-contact-info">
                        <li>
                            <span style="flex-shrink: 0">📍</span>
                            <span><strong>Location</strong><br><a href="https://maps.app.goo.gl/search" target="_blank" style="color:rgba(255,255,255,0.9); text-decoration: underline;">16-21, ICRISAT Colony, Phase 1, Ameenpur, police station road, Beeramguda, Hyderabad, Telangana 502032</a></span>
                        </li>
                        <li>
                            <span style="flex-shrink: 0">🕒</span>
                            <span><strong>Working Hours</strong><br>Mon-Sun: 10 am–10 pm</span>
                        </li>
                    </ul>'''

for f in files:
    if not os.path.exists(f):
        continue
    with open(f, 'r') as file:
        content = file.read()
    
    content = re.sub(r'<ul class="footer-contact-info">.*?</ul>', new_footer_contact, content, flags=re.DOTALL)
    
    if f == 'contact.html':
        content = re.sub(r'<div class="info-row">\s*<div class="info-row-icon">📍</div>.*?</div>\s*</div>', 
            '''<div class="info-row">
                            <div class="info-row-icon">📍</div>
                            <div class="info-row-text">
                                <strong>Clinic Location</strong>
                                <span><a href="https://maps.app.goo.gl/search" target="_blank" style="color:white; text-decoration: underline;">16-21, ICRISAT Colony, Phase 1, Ameenpur, police station road, Beeramguda, Hyderabad, Telangana 502032</a></span>
                            </div>
                        </div>''', content, flags=re.DOTALL)
                        
        content = re.sub(r'<div class="info-row">\s*<div class="info-row-icon">🕒</div>.*?</div>\s*</div>',
            '''<div class="info-row">
                            <div class="info-row-icon">🕒</div>
                            <div class="info-row-text">
                                <strong>Working Hours</strong>
                                <span>Mon-Sun: 10 am–10 pm</span>
                            </div>
                        </div>''', content, flags=re.DOTALL)
                        
    with open(f, 'w') as file:
        file.write(content)
