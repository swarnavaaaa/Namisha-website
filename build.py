import os

pages = [
    {"filename": "index.html", "title": "Home", "content": """
  <!-- Hero Section -->
  <section class="hero">
    <img src="portrait.png" alt="Namisha Chamaria Portrait" class="hero-img">
    <h1>The Singular Space</h1>
    <div class="subtitle">Psychoanalytically-oriented Psychotherapy &bull; Mumbai &amp; Online</div>
    
    <div class="hero-buttons">
      <a href="contact.html" class="btn btn-primary">Reach Out</a>
      <a href="faqs.html" class="btn btn-secondary">Read FAQs</a>
    </div>
  </section>

  <!-- Below Hero / Main Content -->
  <main class="page-content" style="padding-top: 1rem;">
    <div style="text-align: center; margin-bottom: 4rem;">
      <h4 style="text-transform: uppercase; letter-spacing: 0.15em; color: var(--accent-color); font-size: 0.85rem; font-family: var(--font-body);">The Foundation</h4>
    </div>
    
    <div class="quote-box">
      <h3>"Ensuring an atmosphere of trust, safety, and deep reflection."</h3>
    </div>
  </main>
    """},
    {"filename": "about.html", "title": "About", "content": """
  <main class="page-content">
    <div class="page-title">
      <h1>About Namisha</h1>
      <div class="divider"></div>
    </div>
    <div class="content-section two-cols">
      <div>
        <p>I am Namisha Chamaria, a psychotherapist based in Mumbai offering both in-person and online sessions. I hold an M.A. in Applied Psychology from the Tata Institute of Social Sciences (TISS).</p>
        <p style="margin-top: 1rem;">My focus lies in creating a containing space for deep reflection and exploration to facilitate long-lasting change.</p>
      </div>
      <div>
         <img src="portrait.png" alt="Namisha" style="width: 100%; border-radius: 12px; border: 4px solid white; box-shadow: 0 10px 30px rgba(0,0,0,0.05);">
      </div>
    </div>
  </main>
    """},
    {"filename": "psychotherapy.html", "title": "Psychotherapy", "content": """
  <main class="page-content">
    <div class="page-title">
      <h1>Psychoanalytically-oriented Psychotherapy</h1>
      <div class="divider"></div>
    </div>
    <div class="content-section">
      <p>Psychoanalytically-oriented psychotherapy is a deeply relational process. It aims to help individuals understand their unconscious mind, the root causes of their current distress, and unhelpful patterns in their lives.</p>
      <div class="quote-box" style="margin: 2rem auto;">
        <h3>"It is a journey of understanding the unseen narratives that shape our lives."</h3>
      </div>
    </div>
  </main>
    """},
    {"filename": "areas-of-work.html", "title": "Areas of Work", "content": """
  <main class="page-content">
    <div class="page-title">
      <h1>Areas of Work</h1>
      <div class="divider"></div>
    </div>
    <div class="content-section">
      <ul style="list-style-position: inside; font-size: 1.1rem; color: var(--heading-color); line-height: 2;">
        <li>Anxiety & Distress</li>
        <li>Depression & Mood Fluctuations</li>
        <li>Relationship & Attachment Issues</li>
        <li>Trauma & Grief</li>
        <li>Identity & Self-Worth</li>
      </ul>
    </div>
  </main>
    """},
    {"filename": "faqs.html", "title": "FAQs", "content": """
  <main class="page-content">
    <div class="page-title">
      <h1>Frequently Asked Questions</h1>
      <div class="divider"></div>
    </div>
    <div class="content-section">
      <div style="margin-bottom: 2rem;">
        <h3 style="margin-bottom: 0.5rem; color: var(--subheading-color);">How long does a session last?</h3>
        <p>A typical session lasts for 50 minutes.</p>
      </div>
      <div style="margin-bottom: 2rem;">
        <h3 style="margin-bottom: 0.5rem; color: var(--subheading-color);">Do you offer online sessions?</h3>
        <p>Yes, I offer both in-person sessions in Mumbai and online sessions.</p>
      </div>
      <div style="margin-bottom: 2rem;">
        <h3 style="margin-bottom: 0.5rem; color: var(--subheading-color);">What is your cancellation policy?</h3>
        <p>Sessions canceled within 24 hours will be charged in full.</p>
      </div>
    </div>
  </main>
    """},
    {"filename": "resources.html", "title": "Resources", "content": """
  <main class="page-content">
    <div class="page-title">
      <h1>Resources</h1>
      <div class="divider"></div>
    </div>
    <div class="content-section">
      <p>A curated collection of readings, essays, and reflective notes to support your mental health journey.</p>
      <div style="margin-top: 2rem; padding: 2rem; border: 1px dashed var(--accent-color); border-radius: 8px; text-align: center;">
        <p style="color: var(--accent-color);">Articles coming soon.</p>
      </div>
    </div>
  </main>
    """},
    {"filename": "contact.html", "title": "Contact", "content": """
  <main class="page-content">
    <div class="page-title">
      <h1>Reach Out</h1>
      <div class="divider"></div>
    </div>
    <div class="contact-form-container">
        <h3 style="text-align: center; margin-bottom: 2rem;">Send a Message</h3>
        <div class="contact-form">
          <div class="form-group">
            <label for="name">Full Name</label>
            <input type="text" id="name" placeholder="Name" required>
          </div>
          <div class="form-group">
            <label for="email">Email</label>
            <input type="email" id="email" placeholder="Email" required>
          </div>
          <div class="form-group">
            <label for="phone">Phone</label>
            <input type="tel" id="phone" placeholder="Phone">
          </div>
          <div class="form-group">
            <label for="subject">Inquiry</label>
            <input type="text" id="subject" placeholder="Subject">
          </div>
          <div class="form-group full-width">
            <label for="message">Message</label>
            <textarea id="message" placeholder="Message" required></textarea>
          </div>
          <button type="button" id="submit-message" class="btn btn-primary">Send Message</button>
        </div>
    </div>
  </main>
    """}
]

header_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
  new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  }})(window,document,'script','dataLayer','GTM-T8BJ5GRR');</script>
  <!-- End Google Tag Manager -->
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-3RW7G3F08F"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());

    gtag('config', 'G-3RW7G3F08F');
  </script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | The Singular Space</title>
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <meta name="description" content="Namisha Chamaria - Psychoanalytically-oriented Psychotherapy in Mumbai and Online.">
</head>
<body>
  <!-- Google Tag Manager (noscript) -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-T8BJ5GRR"
  height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <!-- End Google Tag Manager (noscript) -->

  <!-- Navigation -->
  <header>
    <a href="index.html" class="logo-container">
      <img src="logo.png" alt="Logo">
      <div class="logo-text">
        <span class="name">Namisha Chamaria</span>
        <span class="credentials">M.A. Applied Psychology, TISS</span>
      </div>
    </a>
    
    <nav class="desktop-nav">
      <ul>
        <li><a href="index.html" class="{act_index}">Home</a></li>
        <li><a href="about.html" class="{act_about}">About</a></li>
        <li><a href="psychotherapy.html" class="{act_psych}">Psychotherapy</a></li>
        <li><a href="areas-of-work.html" class="{act_areas}">Areas of Work</a></li>
        <li><a href="faqs.html" class="{act_faqs}">FAQs</a></li>
        <li><a href="resources.html" class="{act_res}">Resources</a></li>
        <li><a href="contact.html" class="{act_contact}">Contact</a></li>
      </ul>
    </nav>

    <div class="nav-actions">
      <a href="#"><i class="fa-brands fa-linkedin"></i></a>
      <a href="#"><i class="fa-solid fa-leaf"></i></a>
      <a href="#"><i class="fa-solid fa-clipboard-list"></i></a>
      <div class="lang-selector" style="font-family: var(--font-body); font-size: 0.85rem; display: flex; align-items: center; gap: 0.3rem;">
        <i class="fa-solid fa-globe"></i> English <i class="fa-solid fa-chevron-down" style="font-size: 0.6rem;"></i>
      </div>
    </div>
  </header>
"""

footer_template = """
  <!-- Footer -->
  <footer>
    <p>&copy; 2026 The Singular Space. All rights reserved. | Namisha Chamaria</p>
  </footer>

</body>
</html>
"""

for p in pages:
    with open(p["filename"], "w", encoding="utf-8") as f:
        # Determine active class
        nav_classes = {
            "act_index": "active" if p["filename"] == "index.html" else "",
            "act_about": "active" if p["filename"] == "about.html" else "",
            "act_psych": "active" if p["filename"] == "psychotherapy.html" else "",
            "act_areas": "active" if p["filename"] == "areas-of-work.html" else "",
            "act_faqs": "active" if p["filename"] == "faqs.html" else "",
            "act_res": "active" if p["filename"] == "resources.html" else "",
            "act_contact": "active" if p["filename"] == "contact.html" else "",
        }
        
        header = header_template.format(title=p["title"], **nav_classes)
        f.write(header + p["content"] + footer_template)

print("Build complete!")
