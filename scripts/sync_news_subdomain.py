"""Build static SEO HTML pages, index.html, and sitemap.xml for news.infiniteweb.dev.

Run from my-web2 root during GitHub Actions after fetch_blogs.py updates data/blogs.json.
Target directory is passed as first argument (default: _news_repo).
"""
import html
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone

DOMAIN = "news.infiniteweb.dev"
TARGET = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "_news_repo")
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")


def slugify(text, fallback="article"):
    s = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    s = re.sub(r"-{2,}", "-", s)[:80].strip("-")
    return s or fallback


def fix_body_links(body):
    if not body:
        return ""
    body = body.replace('href="services.html"', 'href="https://infiniteweb.dev/services.html"')
    body = body.replace('href="packages.html"', 'href="https://infiniteweb.dev/packages.html"')
    body = body.replace('href="portfolio.html"', 'href="https://infiniteweb.dev/portfolio.html"')
    body = body.replace('href="contact.html"', 'href="https://infiniteweb.dev/contact.html"')
    body = body.replace('href="about.html"', 'href="https://infiniteweb.dev/about.html"')
    body = body.replace('href="tools/index.html"', 'href="https://tools.infiniteweb.dev/"')
    body = body.replace('href="tools/', 'href="https://tools.infiniteweb.dev/')
    body = body.replace('href="predictions.html"', 'href="https://predict.infiniteweb.dev/"')
    return body


def main():
    articles_dir = os.path.join(TARGET, "articles")
    os.makedirs(articles_dir, exist_ok=True)

    # Sync images/blogs/*.webp covers
    if os.path.isdir("images/blogs"):
        dst_img = os.path.join(TARGET, "images", "blogs")
        os.makedirs(dst_img, exist_ok=True)
        for name in os.listdir("images/blogs"):
            src = os.path.join("images/blogs", name)
            if os.path.isfile(src):
                shutil.copy2(src, os.path.join(dst_img, name))

    with open("data/blogs.json", "r", encoding="utf-8") as f:
        blogs_data = json.load(f)

    all_articles = blogs_data.get("articles", [])
    news_articles = [a for a in all_articles if a.get("category") != "Web Design"]

    used_slugs = set()
    entries = []
    sitemap_urls = [
        f"""  <url>
    <loc>https://{DOMAIN}/</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>"""
    ]

    for a in news_articles:
        title = str(a.get("title", "Article")).strip()
        desc = str(a.get("description", title)).strip()
        cat = str(a.get("category", "World News")).strip()
        date_str = str(a.get("date", TODAY)).strip()
        img_rel = str(a.get("image", "images/blogs/world-politics.webp")).lstrip("/")
        body_html = fix_body_links(a.get("body_html", ""))

        base_slug = slugify(title)
        slug = base_slug
        i = 2
        while slug in used_slugs:
            slug = f"{base_slug}-{i}"
            i += 1
        used_slugs.add(slug)

        iso_date = TODAY
        try:
            iso_date = datetime.strptime(date_str, "%b %d, %Y").strftime("%Y-%m-%d")
        except Exception:
            pass

        url = f"https://{DOMAIN}/articles/{slug}.html"
        img_url = f"https://{DOMAIN}/{img_rel}"

        schema = json.dumps(
            {
                "@context": "https://schema.org",
                "@type": "NewsArticle",
                "headline": title,
                "description": desc,
                "image": [img_url],
                "datePublished": iso_date,
                "dateModified": iso_date,
                "author": {"@type": "Organization", "name": "Infinite Creative Editorial"},
                "publisher": {
                    "@type": "Organization",
                    "name": "Infinite News",
                    "logo": {"@type": "ImageObject", "url": f"https://{DOMAIN}/images/logo.png"},
                },
                "mainEntityOfPage": {"@type": "WebPage", "@id": url},
            },
            ensure_ascii=False,
        )

        art_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)} | Infinite News</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Infinite News">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{img_url}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc)}">
  <meta name="twitter:image" content="{img_url}">
  <link rel="icon" type="image/png" sizes="32x32" href="../images/favicon-32x32.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../style.css">
  <script type="application/ld+json">{schema}</script>
  <meta name="google-adsense-account" content="ca-pub-9379887074142843">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9379887074142843" crossorigin="anonymous"></script>
</head>
<body>
  <header class="n-nav">
    <div class="n-nav-in">
      <a href="../index.html" class="n-brand">
        <img src="../images/infinite-emblem.webp" alt="Infinite News Logo" width="38" height="28">
        <span>INFINITE<small>Global News</small></span>
      </a>
      <nav class="n-links">
        <a href="../index.html">All Briefings</a>
        <a href="https://predict.infiniteweb.dev/">Predictions</a>
        <a href="https://tools.infiniteweb.dev/">Free Tools</a>
        <a href="https://infiniteweb.dev/" class="n-cta">Web Design Studio &rarr;</a>
      </nav>
    </div>
  </header>

  <main class="art-wrap">
    <div class="crumb"><a href="../index.html">Home</a> &rsaquo; <span>{html.escape(cat)}</span></div>
    <span class="tag">{html.escape(cat)}</span>
    <h1>{html.escape(title)}</h1>
    <p style="color:#94a3b8;font-size:14px;margin-bottom:8px;">Published {html.escape(date_str)} &bull; Infinite Creative Editorial</p>
    <img src="../{html.escape(img_rel)}" alt="{html.escape(title)}" class="art-hero" loading="eager">
    <article class="art-content">
      {body_html}
    </article>
    <div style="margin-top:40px;padding-top:24px;border-top:1px solid rgba(255,255,255,0.1);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;">
      <a href="../index.html" style="color:#34d399;font-weight:700;">&larr; Back to All Briefings</a>
      <a href="https://predict.infiniteweb.dev/" style="color:#38bdf8;font-weight:700;">Explore AI Predictions &rarr;</a>
    </div>
  </main>

  <footer class="foot">
    &copy; 2026 Infinite News &bull; Part of the Infinite Creative network:
    <a href="https://infiniteweb.dev/">Web Design Studio</a>
    <a href="https://predict.infiniteweb.dev/">AI Predictions</a>
    <a href="https://tools.infiniteweb.dev/">Free Tools</a>
  </footer>
</body>
</html>
"""
        with open(os.path.join(articles_dir, f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(art_page)

        sitemap_urls.append(
            f"""  <url>
    <loc>{url}</loc>
    <lastmod>{iso_date}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>"""
        )

        entries.append(
            {"slug": slug, "title": title, "desc": desc, "cat": cat, "date": date_str, "img": img_rel}
        )

    categories = sorted(list({e["cat"] for e in entries}))
    cat_buttons = ['<button class="cat-btn active" data-cat="All">All</button>'] + [
        f'<button class="cat-btn" data-cat="{html.escape(c)}">{html.escape(c)}</button>'
        for c in categories
    ]
    cards_html = "\n".join(
        f"""      <a class="card" href="articles/{e['slug']}.html" data-cat="{html.escape(e['cat'])}">
        <img src="{html.escape(e['img'])}" alt="{html.escape(e['title'])}" loading="lazy">
        <div class="card-body">
          <span class="tag">{html.escape(e['cat'])}</span>
          <h2>{html.escape(e['title'])}</h2>
          <p>{html.escape(e['desc'])}</p>
          <div class="card-foot"><span>{html.escape(e['date'])}</span><span style="color:#34d399;font-weight:700;">Read &rarr;</span></div>
        </div>
      </a>"""
        for e in entries
    )

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Infinite News — Global Politics, Economy, AI, Climate &amp; Space Briefings</title>
  <meta name="description" content="Original intelligence briefings covering World Politics, Economy &amp; Markets, AI &amp; Tech, Climate &amp; Hazards, Defense &amp; Aerospace, Space &amp; Science, and Vehicles &amp; EVs.">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="https://{DOMAIN}/">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Infinite News">
  <meta property="og:url" content="https://{DOMAIN}/">
  <meta property="og:title" content="Infinite News — Global Briefings &amp; Analysis">
  <meta property="og:description" content="World Politics, Economy, AI &amp; Tech, Climate, Defense, Space, and EV intelligence briefings.">
  <meta property="og:image" content="https://{DOMAIN}/images/logo.png">
  <link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32x32.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
  <meta name="google-adsense-account" content="ca-pub-9379887074142843">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9379887074142843" crossorigin="anonymous"></script>
</head>
<body>
  <header class="n-nav">
    <div class="n-nav-in">
      <a href="index.html" class="n-brand">
        <img src="images/infinite-emblem.webp" alt="Infinite News Logo" width="38" height="28">
        <span>INFINITE<small>Global News</small></span>
      </a>
      <nav class="n-links">
        <a href="index.html" style="color:#04AA6D;">All Briefings</a>
        <a href="https://predict.infiniteweb.dev/">Predictions</a>
        <a href="https://tools.infiniteweb.dev/">Free Tools</a>
        <a href="https://infiniteweb.dev/" class="n-cta">Web Design Studio &rarr;</a>
      </nav>
    </div>
  </header>

  <main class="wrap">
    <div class="hero">
      <div class="eyebrow">Global Intelligence Desk</div>
      <h1>World News, AI, Climate &amp; Markets</h1>
      <p class="sub">Static, fast-loading research briefings covering geopolitics, macroeconomics, technology, defense, climate hazards, space, and EVs.</p>
    </div>

    <div class="cats" id="cats">
      {"".join(cat_buttons)}
    </div>

    <section class="grid" id="grid">
{cards_html}
    </section>
  </main>

  <footer class="foot">
    &copy; 2026 Infinite News &bull; Part of the Infinite Creative network:
    <a href="https://infiniteweb.dev/">Web Design Studio</a>
    <a href="https://predict.infiniteweb.dev/">AI Predictions</a>
    <a href="https://tools.infiniteweb.dev/">Free Tools</a>
  </footer>

  <script>
    document.getElementById('cats').addEventListener('click', e => {{
      const btn = e.target.closest('.cat-btn');
      if (!btn) return;
      const cat = btn.dataset.cat;
      document.querySelectorAll('.cat-btn').forEach(b => b.classList.toggle('active', b === btn));
      document.querySelectorAll('#grid .card').forEach(c => {{
        c.style.display = (cat === 'All' || c.dataset.cat === cat) ? 'flex' : 'none';
      }});
    }});
  </script>
</body>
</html>
"""
    with open(os.path.join(TARGET, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)

    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(sitemap_urls)}
</urlset>
"""
    with open(os.path.join(TARGET, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap_xml)

    print(f"Synced {len(entries)} static articles to {TARGET}")


if __name__ == "__main__":
    main()
