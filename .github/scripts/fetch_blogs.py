#!/usr/bin/env python3
"""
Infinite Creative — Original Human-Style Editorial & AI Blog Publisher
=======================================================================
100% Original, AdSense-Safe Blog Engine (Zero third-party scraping).

Behavior:
  1. Ensures data/blogs.json always contains our curated, original, human-style
     articles covering Global Tools (UK/US/AU/CA), AI & Privacy, Web Design,
     SEO, and Performance Engineering.
  2. When GEMINI_API_KEY is configured in GitHub Secrets, generates 1 fresh,
     original, human-toned editorial article per scheduled run using Gemini
     and prepends it to data/blogs.json (max 30 articles, no duplicates).
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

OUTPUT_FILE = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../data/blogs.json")
)
MAX_ARTICLES = 30

CURATED_ORIGINAL_ARTICLES = [
    {
        "id": "ic_uk_vat_guide_2026",
        "title": "UK VAT Explained (2026): Adding & Removing 20% VAT Without Invoice Mistakes",
        "category": "Finance & Tools",
        "date": "Dec 27, 2026",
        "description": "A practical, plain-English guide for UK freelancers and small businesses on calculating 20% VAT, extracting VAT from gross prices, and avoiding common HMRC invoice errors.",
        "image": "images/blog_1.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>If you run a small business or freelance in the UK, VAT maths looks simple until you have to work backwards from a VAT-inclusive quote. One of the most common mistakes we see on client invoices is subtracting 20% from a gross figure instead of dividing by 1.2 — a tiny slip that silently eats into your profit margin.</p>
<h2>The Two Formulas Every UK Business Needs</h2>
<ul>
  <li><strong>Adding 20% VAT (Net → Gross):</strong> Multiply your net price by <code>1.20</code>. For example, £500 × 1.20 = <strong>£600</strong> (£100 VAT).</li>
  <li><strong>Removing 20% VAT (Gross → Net):</strong> Divide the gross price by <code>1.20</code>. For example, £600 ÷ 1.20 = <strong>£500</strong> (not £480!).</li>
</ul>
<h2>Reduced &amp; Zero-Rated Items</h2>
<p>Not everything sits at the 20% standard rate. Domestic energy and certain energy-saving home installations use the <strong>5% reduced rate</strong> (multiply by <code>1.05</code>), while most groceries, children's clothing, and printed books are <strong>0% zero-rated</strong>.</p>
<h2>Check Your Numbers in 2 Seconds</h2>
<p>Instead of wrestling with spreadsheets before sending a quote, use our free browser-based <a href="tools/uk-vat-calculator.html" style="color:#04AA6D;font-weight:700;">UK VAT Calculator (20% / 5% / Custom)</a> or generate a clean, HMRC-ready PDF directly with our <a href="tools/uk-invoice-generator.html" style="color:#04AA6D;font-weight:700;">Free UK Invoice Generator</a>. Everything runs locally in your browser with zero sign-up.</p>"""
    },
    {
        "id": "ic_bg_remover_privacy_2026",
        "title": "Why You Should Never Upload Private Photos to Random Background Removers",
        "category": "AI & Privacy",
        "date": "Dec 26, 2026",
        "description": "Most free online background removers upload your product photos, IDs, and portraits to third-party servers. Here is how modern on-device WebAssembly AI keeps your files 100% private.",
        "image": "images/blog_2.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Every day, millions of e-commerce sellers, designers, and job seekers drag passport photos, unreleased product prototypes, and family portraits into random "free background remover" sites. Very few people stop to check where that image actually goes.</p>
<h2>The Hidden Cost of Server-Side Photo Tools</h2>
<p>Traditional web tools upload your original high-resolution image to a remote cloud server, process it there, and send back a watermarked or compressed preview. Many free services retain uploaded images for weeks or use them to train future models.</p>
<h2>How On-Device Browser AI Changes Everything</h2>
<p>Thanks to <strong>WebAssembly (WASM)</strong> and modern browser GPU acceleration, AI segmentation models can now run directly inside Chrome, Edge, or Safari on your own laptop or phone. Your image bytes literally never leave your device.</p>
<ul>
  <li><strong>Zero Server Uploads:</strong> Safe for confidential client work, product launches, and personal portraits.</li>
  <li><strong>Full HD Transparent PNG:</strong> No paywalls or blurry 400px previews.</li>
  <li><strong>Works Offline After First Load:</strong> Once the model caches in your browser, removal takes seconds.</li>
</ul>
<p>Try it yourself on our <a href="tools/ai-background-remover.html" style="color:#04AA6D;font-weight:700;">100% Private AI Background Remover</a> — and if you need to shrink the final PNG or convert it to WebP for your online store, pair it with our <a href="tools/image-compressor.html" style="color:#04AA6D;font-weight:700;">Image Compressor &amp; WebP Converter</a>.</p>"""
    },
    {
        "id": "ic_pagespeed_zero_cls_case_study",
        "title": "How We Hit 100/100 SEO & 0.000 Layout Shift (CLS) on a Live Production Site",
        "category": "Web Engineering",
        "date": "Dec 25, 2026",
        "description": "A real-world engineering walkthrough of the exact fixes that eliminated 760ms render-blocking fonts, dropped CLS from 0.273 to 0.000, and pushed SEO to 100/100.",
        "image": "images/blog_3.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Most websites look great on a designer's MacBook over gigabit Wi-Fi, then fall apart on a mid-range Android phone over 4G. When we audited our own production site with Google Lighthouse, three silent bottlenecks stood out immediately.</p>
<h2>1. Deferring Render-Blocking Google Fonts (Saved 760ms)</h2>
<p>A standard <code>&lt;link rel="stylesheet"&gt;</code> to Google Fonts freezes the entire first paint until the CSS file finishes downloading. Switching to <code>rel="preload" as="style"</code> with <code>onload="this.rel='stylesheet'"</code> and <code>display=swap</code> unblocked First Contentful Paint immediately.</p>
<h2>2. Crushing Layout Shift (CLS 0.273 → 0.000)</h2>
<p>Nothing frustrates mobile visitors more than trying to tap a button right as the hero section jumps downwards. Our culprit was a hero heading animating upward with <code>transform</code> and un-sized header elements. Making the hero visible on first paint and setting explicit <code>width</code> and <code>height</code> attributes on every image dropped CLS to a flat <strong>0.000</strong>.</p>
<h2>3. Replacing Slow External Thumbnails with Local WebP</h2>
<p>Third-party screenshot APIs add unpredictable latency and ugly loading spinners. Replacing external preview URLs with locally compressed 800×500 WebP images cut payload sizes by over 70% and made the portfolio grid render instantaneously.</p>
<p>Want your business website engineered to the same Core Web Vitals standard? Explore our <a href="services.html" style="color:#04AA6D;font-weight:700;">Web Design &amp; Technical SEO Services</a> or check transparent pricing on our <a href="packages.html" style="color:#04AA6D;font-weight:700;">Packages Page</a>.</p>"""
    },
    {
        "id": "ic_uk_stamp_duty_mortgage_2026",
        "title": "UK Stamp Duty (SDLT) & Monthly Mortgage Maths: What Buyers Actually Need to Budget",
        "category": "Finance & Tools",
        "date": "Dec 24, 2026",
        "description": "Buying a home in England or Northern Ireland? Learn how Stamp Duty Land Tax bands work, how deposit size affects monthly repayments, and how to stress-test interest rates.",
        "image": "images/blog_1.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>When house-hunting in the UK, most buyers focus purely on the deposit and monthly mortgage payment — and get blindsided by Stamp Duty Land Tax (SDLT) right before exchange of contracts.</p>
<h2>Why SDLT Is Calculated in Slices (Not a Flat Rate)</h2>
<p>Stamp Duty works like income tax: you only pay each percentage on the portion of the property price that falls inside that band, not on the entire purchase price. First-time buyers receive extra relief compared to home movers, while additional properties (buy-to-let or second homes) attract a surcharge on top of standard rates.</p>
<h2>Stress-Testing Your Monthly Mortgage Payment</h2>
<p>Even a 0.5% change in interest rate on a £280,000 mortgage over 25 years can shift your monthly outgoings by £75–£85 per month. Before booking viewings, always test your budget at +1% above today's best fixed deal so you stay comfortable when your initial fixed term ends.</p>
<p>Run your exact England/NI Stamp Duty and monthly repayment breakdown in seconds with our <a href="tools/uk-mortgage-stamp-duty-calculator.html" style="color:#04AA6D;font-weight:700;">Free UK Mortgage &amp; Stamp Duty Calculator</a>.</p>"""
    },
    {
        "id": "ic_pdf_to_word_privacy_guide",
        "title": "How to Convert & Merge PDFs Safely Without Uploading Confidential Contracts",
        "category": "AI & Privacy",
        "date": "Dec 23, 2026",
        "description": "Contracts, bank statements, and CVs contain sensitive personal data. Discover how browser-native PDF tools let you convert PDF to Word, merge, and split files locally.",
        "image": "images/blog_2.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Need to merge two signed contracts or extract text from a PDF into Microsoft Word? Most people search Google, click the first PDF site, and upload a document containing their home address, signature, and bank details to an unknown server.</p>
<h2>A Better Way: Client-Side PDF Processing</h2>
<p>Modern JavaScript libraries like <code>pdf-lib</code> and <code>PDF.js</code> run right inside your browser tab. When you drop a PDF into a client-side tool, your own CPU merges the pages or extracts the text into a clean <code>.docx</code> Word document — zero network upload required.</p>
<ul>
  <li><strong>Merge Multiple PDFs:</strong> Combine invoices, CVs, and cover letters in exact page order.</li>
  <li><strong>Split Specific Pages:</strong> Extract just pages 3–5 from a 60-page report in one click.</li>
  <li><strong>PDF to Editable Word:</strong> Pull clean text straight into a Word-compatible file without retyping.</li>
</ul>
<p>Bookmark both of our free, no-upload tools: <a href="tools/pdf-to-word-converter.html" style="color:#04AA6D;font-weight:700;">PDF to Word Converter</a> and <a href="tools/merge-split-pdf.html" style="color:#04AA6D;font-weight:700;">Merge &amp; Split PDF Tool</a>.</p>"""
    },
    {
        "id": "ic_us_sales_tax_mortgage_guide",
        "title": "US Sales Tax & Home Mortgage Planning (2026): Quick Reference for Buyers & Freelancers",
        "category": "Finance & Tools",
        "date": "Dec 22, 2026",
        "description": "Why US sales tax varies from 0% in Oregon to over 10% in parts of California and Washington, plus how property tax and HOA fees impact your real monthly mortgage payment.",
        "image": "images/blog_3.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Unlike countries with a single national VAT rate, the United States combines state, county, and city sales taxes — meaning two shops ten miles apart can charge different tax percentages on the exact same purchase.</p>
<h2>States With 0% State Sales Tax</h2>
<p>Five US states — <strong>Alaska, Delaware, Montana, New Hampshire, and Oregon</strong> — levy no state-level sales tax (though some local municipalities in Alaska do charge a local tax). Meanwhile, combined state + local rates in states like Louisiana, Tennessee, and California often exceed 9%.</p>
<h2>The Real Monthly Cost of a US Home Mortgage</h2>
<p>When estimating a 30-year fixed US mortgage, remember the <strong>PITI</strong> rule: Principal, Interest, Property Taxes, and Homeowners Insurance. Checking principal and interest alone can underestimate your real monthly payment by $300–$600+.</p>
<p>Calculate both instantly in USD with our <a href="tools/us-sales-tax-mortgage-calculator.html" style="color:#04AA6D;font-weight:700;">US Sales Tax &amp; Mortgage Calculator</a>.</p>"""
    },
    {
        "id": "ic_website_cost_2026_guide",
        "title": "How Much Does a Professional Business Website Cost in 2026? (Honest Breakdown)",
        "category": "Web Design",
        "date": "Dec 21, 2026",
        "description": "From landing pages to full e-commerce stores — here is what actually drives website pricing, what you should never overpay for, and how to measure ROI.",
        "image": "images/blog_1.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Ask five web agencies how much a business website costs and you will get five wildly different quotes. The truth is, a website isn't priced by "number of pages" — it's priced by the business job it needs to perform.</p>
<h2>The Three Realistic Tiers</h2>
<ul>
  <li><strong>Starter / Landing Page:</strong> Ideal for consultants, local clinics, and new brands that need a fast, mobile-first online presence with WhatsApp &amp; Google Maps lead capture.</li>
  <li><strong>Business / Corporate Website:</strong> Multi-page architecture, custom UI/UX, technical SEO schema, portfolio showcase, and fast Core Web Vitals built to rank on Google and win high-ticket inquiries.</li>
  <li><strong>E-Commerce / Custom Web App:</strong> Product catalog, cart, payment gateways (Stripe, PayHere, Apple Pay), inventory dashboard, and automated email notifications.</li>
</ul>
<h2>3 Things That Separate a Cheap Site from a Client-Winning Site</h2>
<p>1) <strong>Mobile speed under 2 seconds</strong>, 2) <strong>Clear call-to-action above the fold</strong>, and 3) <strong>Technical SEO built into the code from day one</strong> (schema markup, clean headings, compressed WebP imagery).</p>
<p>See our transparent, one-time pricing tiers on the <a href="packages.html" style="color:#04AA6D;font-weight:700;">Packages Page</a> or explore live client results in our <a href="portfolio.html" style="color:#04AA6D;font-weight:700;">Web Design Portfolio</a>.</p>"""
    },
    {
        "id": "ic_australia_gst_super_2026",
        "title": "Australia 10% GST & Superannuation Made Easy: The 1/11th Rule Explained",
        "category": "Finance & Tools",
        "date": "Dec 20, 2026",
        "description": "Everything Australian freelancers and small business owners need to know about the 10% GST threshold, the 1/11th extraction trick, and Superannuation Guarantee calculations.",
        "image": "images/blog_2.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Australia's 10% Goods and Services Tax (GST) is refreshingly straightforward once you know the <strong>1/11th rule</strong> — a mental shortcut every Aussie accountant swears by.</p>
<h2>Adding vs Removing 10% GST in Australia</h2>
<ul>
  <li><strong>Add GST:</strong> Multiply the base price by <code>1.10</code> (or add 10%). Example: A$1,000 + 10% = <strong>A$1,100</strong>.</li>
  <li><strong>Find the GST inside a GST-inclusive price:</strong> Divide the total by <code>11</code>. Example: A$1,100 ÷ 11 = <strong>A$100 GST</strong> (and A$1,000 ex-GST).</li>
</ul>
<h2>When Must You Register for GST?</h2>
<p>You must register with the ATO once your annual GST turnover reaches <strong>A$75,000</strong> (or A$150,000 for non-profit organisations) — or from dollar one if you drive for rideshare platforms like Uber.</p>
<p>Calculate GST, Australian income tax estimates, and Superannuation Guarantee contributions instantly with our <a href="tools/australia-gst-tax-calculator.html" style="color:#04AA6D;font-weight:700;">Australia GST &amp; Tax Calculator</a>.</p>"""
    },
    {
        "id": "ic_canada_gst_hst_provinces",
        "title": "Canada GST, HST & PST by Province (2026): Complete Quick-Check Guide",
        "category": "Finance & Tools",
        "date": "Dec 19, 2026",
        "description": "From 5% GST in Alberta to 13% HST in Ontario and 14.975% GST+QST in Quebec — a clear breakdown of Canadian sales tax rules for online sellers and contractors.",
        "image": "images/blog_3.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Invoicing clients across Canadian provinces can get confusing fast because Canada uses three overlapping systems: federal <strong>GST (5%)</strong>, combined <strong>HST (13%–15%)</strong>, and separate provincial <strong>PST/QST</strong>.</p>
<h2>Quick Province Cheat Sheet</h2>
<ul>
  <li><strong>Alberta, NWT, Nunavut, Yukon:</strong> 5% GST only.</li>
  <li><strong>Ontario:</strong> 13% HST.</li>
  <li><strong>Nova Scotia, New Brunswick, PEI, Newfoundland:</strong> 14%–15% HST.</li>
  <li><strong>British Columbia (12%), Saskatchewan (11%), Manitoba (12%):</strong> 5% GST + Provincial PST.</li>
  <li><strong>Quebec:</strong> 5% GST + 9.975% QST (14.975% combined).</li>
</ul>
<p>Remember the <strong>Place of Supply rule</strong>: generally, you charge the tax rate of the <em>customer's</em> province, not your own. Double-check any invoice total in seconds with our <a href="tools/canada-gst-hst-calculator.html" style="color:#04AA6D;font-weight:700;">Canada GST / HST / PST Calculator</a>.</p>"""
    },
    {
        "id": "ic_webp_image_compression_seo",
        "title": "WebP vs JPG vs PNG in 2026: How Image Compression Directly Lifts Google Rankings",
        "category": "Web Engineering",
        "date": "Dec 18, 2026",
        "description": "Uncompressed hero images are the #1 cause of slow mobile websites. Learn which format to pick for every use case and how to shrink files by 70% without losing crispness.",
        "image": "images/blog_1.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>If your website takes more than 3 seconds to load on a mobile phone, more than half of your visitors leave before reading a single headline. In 9 out of 10 site audits we run, oversized PNG and JPG images are the #1 culprit.</p>
<h2>Which Format Should You Use?</h2>
<ul>
  <li><strong>WebP (Best Default for Web):</strong> 25%–35% smaller than JPG and up to 70% smaller than PNG, supporting both transparency and sharp photographic detail across every modern browser.</li>
  <li><strong>JPG:</strong> Great fallback for photography when sharing via email or legacy software.</li>
  <li><strong>PNG:</strong> Reserve for lossless screenshots, UI icons, or transparent assets that need pixel-exact edges.</li>
</ul>
<h2>The 80% Quality Sweet Spot</h2>
<p>Compressing an image to <strong>78%–82% WebP quality</strong> usually cuts file size by 65%–80% with zero visible difference to the human eye — instantly boosting your Largest Contentful Paint (LCP) score.</p>
<p>Batch-compress and convert your images right in your browser (zero upload) using our <a href="tools/image-compressor.html" style="color:#04AA6D;font-weight:700;">Free Image Compressor &amp; WebP Converter</a>.</p>"""
    },
    {
        "id": "ic_uk_salary_take_home_2026",
        "title": "UK Take-Home Pay Explained (2025/26): Personal Allowance, Tax Code 1257L & NI",
        "category": "Finance & Tools",
        "date": "Dec 17, 2026",
        "description": "Got a new UK job offer or pay rise? Understand exactly how Income Tax bands, 8% Employee National Insurance, and pension contributions turn gross salary into net take-home pay.",
        "image": "images/blog_2.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Comparing two UK job offers on gross salary alone rarely tells the full story. Once you factor in Income Tax, National Insurance, workplace pension contributions, and student loan repayments, your monthly net pay can look quite different.</p>
<h2>How Tax Code 1257L Works</h2>
<p>Most UK employees have the standard tax code <code>1257L</code>, meaning the first <strong>£12,570</strong> you earn each tax year is completely free of Income Tax. Earnings from £12,571 to £50,270 are taxed at the <strong>20% Basic Rate</strong>, and earnings from £50,271 to £125,140 at the <strong>40% Higher Rate</strong> (England, Wales &amp; NI).</p>
<h2>Don't Forget Pension Tax Relief</h2>
<p>Contributing 5% into a workplace pension doesn't reduce your take-home pay by a full 5% — because pension contributions receive tax relief, lowering the Income Tax you owe on that slice of income.</p>
<p>See your exact monthly, weekly, and annual net pay breakdown with our <a href="tools/uk-salary-calculator.html" style="color:#04AA6D;font-weight:700;">UK Salary &amp; Take-Home Pay Calculator</a>.</p>"""
    },
    {
        "id": "ic_qr_codes_conversion_tips",
        "title": "QR Codes That Actually Get Scanned: WiFi, WhatsApp & Business Card Best Practices",
        "category": "Web Design",
        "date": "Dec 16, 2026",
        "description": "Why static QR codes never expire, how to create instant Guest WiFi and WhatsApp chat QR codes, and the contrast rules that prevent scanning failures in print.",
        "image": "images/blog_3.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Have you ever printed 500 flyers with a "free" QR code, only for the QR code to stop working 14 days later with a "Trial Expired" page? That happens when sites wrap your link in a paid redirect tracker instead of generating a true <strong>static QR code</strong>.</p>
<h2>3 High-Impact Ways Small Businesses Use Static QR Codes</h2>
<ul>
  <li><strong>Instant WhatsApp Quote QR:</strong> Put a pre-filled WhatsApp QR on shop counters, delivery boxes, and vehicle wraps so customers message you in one tap.</li>
  <li><strong>Guest WiFi QR for Cafés &amp; Offices:</strong> Customers scan and connect automatically without typing long passwords.</li>
  <li><strong>Google Review Standee:</strong> Link directly to your Google Business review page to multiply 5-star reviews effortlessly.</li>
</ul>
<p>Generate permanent, watermark-free, never-expiring QR codes in seconds with our <a href="tools/qr-code-generator.html" style="color:#04AA6D;font-weight:700;">Free QR Code Generator (URL / WiFi / WhatsApp)</a>.</p>"""
    }
]


def generate_gemini_article(existing_titles):
    """
    Optional: If GEMINI_API_KEY is set in GitHub Secrets, generate 1 brand-new,
    100% original, human-style article using Gemini 2.5 Flash.
    """
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("INFO: GEMINI_API_KEY not set — keeping curated original editorial library (zero scraping).")
        return None

    today_str = datetime.now(timezone.utc).strftime("%b %d, %Y").replace(" 0", " ")
    existing_list = "\n".join(f"- {t}" for t in existing_titles[:20])

    prompt = f"""You are a senior human editorial writer for Infinite Creative Web Design (https://infiniteweb.dev).
Write ONE fresh, genuinely helpful, engaging, human-style blog article (550-800 words) for small business owners, freelancers, or web developers in the UK, US, Australia, Canada, or Sri Lanka.

Pick ONE fresh topic that is NOT in this existing list:
{existing_list}

Good topic areas: Web Design ROI, Core Web Vitals, Practical SEO, AI Productivity & Privacy, UK/US/AU/CA small business invoicing/tax tips, E-commerce conversion optimization, Modern CSS/JS engineering.

Strict rules:
- Sound like a real experienced human practitioner (clear, conversational, zero AI clichés like "In today's fast-paced digital landscape" or "delve into").
- Use clean semantic HTML inside body_html (<p>, <h2>, <ul>, <li>, <strong>, <code>). No <html> or <body> wrapper tags.
- Include 1 natural internal link to either tools/index.html, services.html, or packages.html.
- Return ONLY valid JSON with exact keys:
  "title" (string, under 75 chars),
  "category" (one of: "Web Design", "Web Engineering", "AI & Privacy", "Finance & Tools", "SEO & Growth"),
  "description" (string, 120-160 chars),
  "body_html" (string, clean HTML)
"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.75,
            "responseMimeType": "application/json"
        }
    }

    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urllib.request.urlopen(req, timeout=45) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
        text = raw["candidates"][0]["content"]["parts"][0]["text"]
        article_data = json.loads(text)

        title = article_data.get("title", "").strip()
        body_html = article_data.get("body_html", "").strip()
        desc = article_data.get("description", "").strip()
        cat = article_data.get("category", "Web Engineering").strip()

        if not title or len(body_html) < 400:
            print("WARN: Generated article too short; skipping.")
            return None

        slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")[:40]
        img_choices = ["images/blog_1.webp", "images/blog_2.webp", "images/blog_3.webp"]
        img = img_choices[len(existing_titles) % len(img_choices)]

        return {
            "id": f"ic_ai_{slug}_{datetime.now(timezone.utc).strftime('%Y%m%d')}",
            "title": title,
            "category": cat,
            "date": today_str,
            "description": desc,
            "image": img,
            "body_html": body_html,
            "source": "Infinite Creative Editorial",
            "fetched_at": datetime.now(timezone.utc).isoformat()
        }
    except Exception as exc:
        print(f"WARN: Gemini generation skipped ({exc})")
        return None


def main():
    now_iso = datetime.now(timezone.utc).isoformat()

    existing_original = []
    if os.path.exists(OUTPUT_FILE):
        try:
            with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
                old = json.load(f)
            for art in old.get("articles", []):
                # Purge any legacy scraped Dev.to / Hacker News / TechCrunch posts
                src = (art.get("source") or "").lower()
                if "infinite creative" in src or str(art.get("id", "")).startswith("ic_"):
                    existing_original.append(art)
        except Exception:
            existing_original = []

    # Merge curated originals (avoiding duplicate IDs)
    by_id = {}
    for art in existing_original:
        by_id[art["id"]] = art
    for art in CURATED_ORIGINAL_ARTICLES:
        if art["id"] not in by_id:
            entry = dict(art)
            entry["fetched_at"] = now_iso
            by_id[entry["id"]] = entry

    articles = list(by_id.values())

    # Optional: generate 1 brand-new human-style article via Gemini if API key is present
    new_art = generate_gemini_article([a["title"] for a in articles])
    if new_art and new_art["id"] not in by_id:
        articles.insert(0, new_art)
        print(f"PUBLISHED NEW ORIGINAL ARTICLE: {new_art['title']}")

    articles = articles[:MAX_ARTICLES]

    payload = {
        "updated_at": now_iso,
        "count": len(articles),
        "articles": articles
    }

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print(f"SUCCESS: Saved {len(articles)} 100% original editorial articles to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
