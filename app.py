import secrets
import string
import random
from flask import Flask, render_template, request

app = Flask(__name__)

# Google Search Console Verification
@app.route("/google6d5706dee05cb713.html")
def google_verify():
    return "google-site-verification: google6d5706dee05cb713.html"

def create_unbreakable_password(length, use_upper, use_numbers, use_symbols):
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase if use_upper else ""
    digits = string.digits if use_numbers else ""
    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?" if use_symbols else ""

    all_chars = lower + upper + digits + symbols
    
    password_list = [secrets.choice(lower)]
    if use_upper:
        password_list.append(secrets.choice(upper))
    if use_numbers:
        password_list.append(secrets.choice(digits))
    if use_symbols:
        password_list.append(secrets.choice(symbols))

    remaining = length - len(password_list)
    for i in range(remaining):
        password_list.append(secrets.choice(all_chars))

    random.SystemRandom().shuffle(password_list)
    return "".join(password_list)

def check_password_strength(pwd):
    score = 0
    tips = []
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    for ch in pwd:
        if ch.islower():
            has_lower = True
        elif ch.isupper():
            has_upper = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_symbol = True

    if len(pwd) >= 12:
        score += 2
    elif len(pwd) >= 8:
        score += 1
    else:
        tips.append("Use at least 12 characters.")

    if has_lower:
        score += 1
    else:
        tips.append("Add lowercase letters (a-z).")

    if has_upper:
        score += 1
    else:
        tips.append("Add uppercase letters (A-Z).")

    if has_digit:
        score += 1
    else:
        tips.append("Add numbers (0-9).")

    if has_symbol:
        score += 1
    else:
        tips.append("Add special symbols (!@#$%).")

    if score <= 2:
        return "Weak", "Cracked in seconds", tips
    elif score <= 4:
        return "Medium", "Cracked in a few days", tips
    else:
        return "Unbreakable", "Centuries to crack", tips

# 1. Home Page (All Tools Hub)
@app.route("/")
def home():
    return render_template("index.html")

# 2. Password Generator & Strength Checker Tool
@app.route("/password-generator", methods=["GET", "POST"])
def password_tool():
    gen_password = create_unbreakable_password(16, True, True, True)
    length = 16
    use_upper = True
    use_numbers = True
    use_symbols = True
    checked_pwd = ""
    strength_label = ""
    crack_time = ""
    tips = []

    if request.method == "POST":
        action = request.form.get("action")
        if action == "generate":
            length = int(request.form.get("length", 16))
            use_upper = "uppercase" in request.form
            use_numbers = "numbers" in request.form
            use_symbols = "symbols" in request.form
            gen_password = create_unbreakable_password(length, use_upper, use_numbers, use_symbols)
        elif action == "check":
            checked_pwd = request.form.get("check_input", "")
            if checked_pwd:
                strength_label, crack_time, tips = check_password_strength(checked_pwd)

    return render_template(
        "password.html",
        gen_password=gen_password,
        length=length,
        use_upper=use_upper,
        use_numbers=use_numbers,
        use_symbols=use_symbols,
        checked_pwd=checked_pwd,
        strength_label=strength_label,
        crack_time=crack_time,
        tips=tips
    )

# 3. Word & Character Counter Tool
@app.route("/word-counter")
def word_counter():
    return render_template("word_counter.html")

# 4. About Us Page
@app.route("/about")
def about():
    return render_template("about.html")

# 5. Privacy Policy Page
@app.route("/privacy-policy")
def privacy():
    return render_template("privacy.html")

# 6. Contact Us Page
@app.route("/contact")
def contact():
    return render_template("contact.html")

# 7. Terms of Service Page
@app.route("/terms")
def terms():
    return render_template("terms.html")

@app.route("/image-compressor")
def image_compressor():
    return render_template("image_compressor.html")

@app.route("/pdf-converter")
def pdf_converter():
    return render_template("pdf_converter.html")

@app.route('/background-remover')
def background_remove():
    return render_template('background-remove.html')

@app.route('/passport-photo-marker')
def passport_photo_marker():
    return render_template('passport-photo-marker.html')

@app.route('/gst-calculator')
def gst_calculator():
    return render_template('gst-calculator.html')

@app.route('/emi-calculator')
def emi_calculator():
    return render_template('emi-calculator.html')

@app.route('/tax-calculator')
def tax_calculator():
    return render_template('tax-calculator.html')

@app.route('/us-paycheck-calculator')
def us_paycheck_calculator():
    return render_template('us-paycheck-calculator.html')

@app.route('/us-auto-loan-calculator')
def us_auto_loan_calculator():
    return render_template('us-auto-loan-calculator.html')

@app.route('/us-tip-calculator')
def us_tip_calculator():
    return render_template('us-tip-calculator.html')

@app.route('/us-mortgage-calculator')
def us_mortgage_calculator():
    return render_template('us-mortgage-calculator.html')

@app.route('/ai-email-writer')
def ai_email_writer():
    return render_template('ai-email-writer.html')

@app.route('/youtube-tiktok-calculator')
def youtube_tiktok_calculator():
    return render_template('youtube-tiktok-calculator.html')

@app.route('/freelancer-rate-calculator')
def freelancer_rate_calculator():
    return render_template('freelancer-rate-calculator.html')

@app.route('/compound-interest-calculator')
def compound_interest_calculator():
    return render_template('compound-interest-calculator.html')

@app.route('/qr-text-tools')
def qr_text_tools():
    return render_template('qr-text-tools.html')

from flask import Response

@app.route('/sitemap.xml')
def sitemap():
    base_url = "https://smartwebtoolspro.com"
    pages = [
        "", "/about", "/contact", "/privacy-policy", "/terms",
        "/qr-text-tools", "/compound-interest-calculator",
        "/freelancer-rate-calculator", "/credit-card-calculator",
        "/youtube-tiktok-calculator", "/ai-email-writer",
        "/us-mortgage-calculator", "/us-paycheck-calculator",
        "/us-auto-loan-calculator", "/us-tip-calculator",
        "/background-remover", "/passport-photo-maker",
        "/image-compressor", "/pdf-converter",
        "/password-generator", "/word-counter",
        "/gst-calculator", "/emi-calculator", "/tax-calculator"
    ]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>']
    ns = "http://www." + "sitemaps.org" + "/schemas/sitemap/0.9"
    xml.append(f'<urlset xmlns="{ns}">')
    for p in pages:
        xml.append(f'  <url><loc>{base_url}{p}</loc><changefreq>weekly</changefreq></url>')
    xml.append('</urlset>')
    return Response("\n".join(xml), mimetype="application/xml")

if __name__ == "__main__":
    app.run(debug=True)