import os
import re

file_path = 'services.html'

with open(file_path, 'r') as file:
    content = file.read()

# Fix implants section
content = content.replace('''    <section id="implants" class="service-detail-section">
        <div class="container service-detail-grid">
            <div class="service-text fade-up">
                <span class="badge">Restoration</span>
                <h2>Dental Implants & Tooth Replacement</h2>
                <p>Missing teeth can affect your confidence and ability to eat. We provide permanent, incredibly strong
                    replacements that look and feel completely natural.</p>
                <ul class="service-list-large">
                    <li>Surgical Dental Implant Fixing</li>
                    <li>Precision Milled Ceramic Crowns</li>
                    <li>Full Mouth Bridges & Prosthodontics</li>
                </ul>
                <div class="service-image fade-up delay-200">
                    <img src="crown-implant.jpg" alt="3D CBCT Machine">
                </div>
            </div>
    </section>''', '''    <section id="implants" class="service-detail-section">
        <div class="container service-detail-grid reverse">
            <div class="service-text fade-up">
                <span class="badge">Restoration</span>
                <h2>Dental Implants & Tooth Replacement</h2>
                <p>Missing teeth can affect your confidence and ability to eat. We provide permanent, incredibly strong
                    replacements that look and feel completely natural.</p>
                <ul class="service-list-large">
                    <li>Surgical Dental Implant Fixing</li>
                    <li>Precision Milled Ceramic Crowns</li>
                    <li>Full Mouth Bridges & Prosthodontics</li>
                </ul>
            </div>
            <div class="service-image fade-up delay-200">
                <img src="crown-implant.jpg" alt="3D CBCT Machine">
            </div>
        </div>
    </section>''')

# Fix restoration section
content = content.replace('''    <section id="restoration" class="service-detail-section section-bg-page">
        <div class="container service-detail-grid reverse">
            <div class="service-text fade-up">
                <span class="badge">Endodontics</span>
                <h2>Root Canal & Restorative Care</h2>
                <p>Save your natural teeth with our painless root canal treatments. We utilize digital apex locators and
                    3D scanners to ensure the infection is cleared and the final crown fits perfectly.</p>
                <ul class="service-list-large">
                    <li>Painless Single & Multi-visit RCT</li>
                    <li>Crown Design using 3D Scanner Data</li>
                    <li>Tooth-colored Fillings</li>
                </ul>
                <div class="service-image fade-up delay-200">
                    <img src="root-canal.jpg" alt="3D CBCT Machine">
                </div>
            </div>
    </section>''', '''    <section id="restoration" class="service-detail-section section-bg-page">
        <div class="container service-detail-grid reverse">
            <div class="service-text fade-up">
                <span class="badge">Endodontics</span>
                <h2>Root Canal & Restorative Care</h2>
                <p>Save your natural teeth with our painless root canal treatments. We utilize digital apex locators and
                    3D scanners to ensure the infection is cleared and the final crown fits perfectly.</p>
                <ul class="service-list-large">
                    <li>Painless Single & Multi-visit RCT</li>
                    <li>Crown Design using 3D Scanner Data</li>
                    <li>Tooth-colored Fillings</li>
                </ul>
            </div>
            <div class="service-image fade-up delay-200">
                <img src="root-canal.jpg" alt="3D CBCT Machine">
            </div>
        </div>
    </section>''')

# Fix cosmetic section
content = content.replace('''    <section id="cosmetic" class="service-detail-section">
        <div class="container service-detail-grid">
            <div class="service-text fade-up">
                <span class="badge">Aesthetics</span>
                <h2>Cosmetic & Smile Enhancement</h2>
                <p>Your smile is your signature. We offer advanced aesthetic procedures to align, brighten, and
                    perfectly shape your teeth.</p>
                <ul class="service-list-large">
                    <li>Custom Digital Smile Design</li>
                    <li>Invisible Clear Aligners</li>
                    <li>Porcelain Veneers</li>
                </ul>
            </div>
            <div class="service-image fade-up delay-200">
                <img src="aligner.jpg" alt="3D CBCT Machine">
            </div>
    </section>''', '''    <section id="cosmetic" class="service-detail-section">
        <div class="container service-detail-grid reverse">
            <div class="service-text fade-up">
                <span class="badge">Aesthetics</span>
                <h2>Cosmetic & Smile Enhancement</h2>
                <p>Your smile is your signature. We offer advanced aesthetic procedures to align, brighten, and
                    perfectly shape your teeth.</p>
                <ul class="service-list-large">
                    <li>Custom Digital Smile Design</li>
                    <li>Invisible Clear Aligners</li>
                    <li>Porcelain Veneers</li>
                </ul>
            </div>
            <div class="service-image fade-up delay-200">
                <img src="aligner.jpg" alt="3D CBCT Machine">
            </div>
        </div>
    </section>''')

# Fix laser section
content = content.replace('''    <section id="laser" class="service-detail-section section-bg-page">
        <div class="container service-detail-grid reverse">
            <div class="service-text fade-up">
                <span class="badge">Prevention</span>
                <h2>Laser & Preventive Care</h2>
                <p>Maintaining oral health is easier than ever. We use modern scalers and lasers to perform deep
                    cleaning and gum therapies with minimal to no discomfort.</p>
                <ul class="service-list-large">
                    <li>Minimally Invasive Laser Dentistry</li>
                    <li>Ultrasonic Deep Scaling</li>
                    <li>Air Polishing for Stain Removal</li>
                </ul>
                <div class="service-image fade-up delay-200">
                    <img src="laser-treat.jpg" alt="3D CBCT Machine">
                </div>
    </section>''', '''    <section id="laser" class="service-detail-section section-bg-page">
        <div class="container service-detail-grid reverse">
            <div class="service-text fade-up">
                <span class="badge">Prevention</span>
                <h2>Laser & Preventive Care</h2>
                <p>Maintaining oral health is easier than ever. We use modern scalers and lasers to perform deep
                    cleaning and gum therapies with minimal to no discomfort.</p>
                <ul class="service-list-large">
                    <li>Minimally Invasive Laser Dentistry</li>
                    <li>Ultrasonic Deep Scaling</li>
                    <li>Air Polishing for Stain Removal</li>
                </ul>
            </div>
            <div class="service-image fade-up delay-200">
                <img src="laser-treat.jpg" alt="3D CBCT Machine">
            </div>
        </div>
    </section>''')

with open(file_path, 'w') as file:
    file.write(content)
