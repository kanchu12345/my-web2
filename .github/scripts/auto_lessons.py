#!/usr/bin/env python3
"""
Autonomous Tutorial & Lesson Publisher Bot
Author: Infinite Creative Web Design
Purpose: Automatically expands and enriches the Infinite Academy tutorials database with structured lessons, live code playgrounds, and interactive quizzes.
"""

import os
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def build_curriculum():
    return {
        "html": [
            {
                "id": "html_intro",
                "title": "HTML5 Architecture & Boilerplate",
                "readTime": "4 min read",
                "summary": "Learn how the modern web is structured using semantic HTML5 markup.",
                "content": "<p class='lead'>HTML5 is the universal foundation of every website on the planet. It organizes content into a logical, accessible Document Object Model (DOM) that browsers and search engines can interpret.</p><div class='pro-tip-card'><div class='pro-tip-header'><span class='pro-badge'>💡 Agency Best Practice</span><strong>Mobile-First Viewport & SEO Readiness</strong></div><p>Always declare <code>&lt;!DOCTYPE html&gt;</code> and include <code>&lt;meta name='viewport' content='width=device-width, initial-scale=1.0'&gt;</code> to ensure responsive scaling on mobile screens.</p></div>",
                "code": "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"UTF-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n  <title>Modern Web App</title>\n  <style>\n    body { font-family: sans-serif; background: #0b0f19; color: #fff; padding: 20px; }\n    .btn { background: #04AA6D; color: white; padding: 10px 20px; border: none; border-radius: 6px; cursor: pointer; font-weight: bold; }\n  </style>\n</head>\n<body>\n  <h2>🚀 Infinite Academy HTML5</h2>\n  <button class=\"btn\" onclick=\"alert('HTML5 Loaded!')\">Click Me</button>\n</body>\n</html>",
                "keyTakeaways": [
                    "<!DOCTYPE html> tells the browser to use modern HTML5 rendering.",
                    "<html lang='en'> declares page language for accessibility.",
                    "The <head> stores metadata, while <body> renders visible interface."
                ],
                "challenge": {
                    "question": "Why is the viewport meta tag critical in modern web design?",
                    "options": [
                        "It changes the website background color automatically",
                        "It instructs mobile devices how to scale and fit the website to the screen width",
                        "It is required for JavaScript to run",
                        "It increases internet connection speed"
                    ],
                    "answer": 1,
                    "explanation": "The viewport tag ensures mobile browsers render websites at 1:1 pixel scale without desktop zooming."
                }
            },
            {
                "id": "html_semantics",
                "title": "Semantic Elements & Accessibility",
                "readTime": "5 min read",
                "summary": "Structure your pages with semantic tags that search engines and screen readers love.",
                "content": "<p class='lead'>Semantic HTML conveys meaning to humans, web crawlers, and assistive technologies rather than generic division boxes.</p>",
                "code": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n  body { font-family: sans-serif; background: #0f172a; color: #fff; padding: 20px; }\n  header, nav, main, footer { background: #1e293b; padding: 12px; margin-bottom: 10px; border-radius: 6px; }\n  a { color: #04AA6D; text-decoration: none; margin-right: 15px; }\n</style>\n</head>\n<body>\n  <header><h3>Infinite Design Studio</h3></header>\n  <nav><a href=\"#\">Home</a><a href=\"#\">Packages</a><a href=\"#\">Contact</a></nav>\n  <main><p>Semantic landmarks improve Google ranking and screen-reader accessibility.</p></main>\n  <footer><small>&copy; 2026 Infinite Creative</small></footer>\n</body>\n</html>",
                "keyTakeaways": [
                    "Semantic tags give meaning to content for superior SEO and accessibility.",
                    "Use exactly one <main> element per page.",
                    "Wrap independent reusable content in <article>."
                ],
                "challenge": {
                    "question": "How many <main> tags should exist on a single HTML webpage?",
                    "options": ["Unlimited", "As many as sections", "Exactly one", "None"],
                    "answer": 2,
                    "explanation": "The <main> tag represents the unique dominant content and must appear only once."
                }
            },
            {
                "id": "html_forms",
                "title": "Modern Interactive Forms & Validation",
                "readTime": "6 min read",
                "summary": "Build high-converting, mobile-friendly forms with native HTML5 input validation.",
                "content": "<p class='lead'>Forms turn visitors into paying clients. HTML5 provides built-in client-side validation attributes like required and specialized input types.</p>",
                "code": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n  body { font-family: sans-serif; background: #0b0f19; color: #fff; padding: 20px; }\n  .form-box { max-width: 400px; background: #1e293b; padding: 20px; border-radius: 8px; }\n  input, select { width: 100%; padding: 8px; margin: 8px 0 16px; background: #0f172a; border: 1px solid #475569; color: #fff; border-radius: 4px; box-sizing: border-box; }\n  .btn { width: 100%; background: #04AA6D; color: white; padding: 10px; border: none; border-radius: 4px; font-weight: bold; cursor: pointer; }\n</style>\n</head>\n<body>\n  <div class=\"form-box\">\n    <h3>Get a Quote</h3>\n    <form onsubmit=\"event.preventDefault(); alert('Inquiry Sent!');\">\n      <label>Name:</label><input type=\"text\" required placeholder=\"Your Name\">\n      <label>Email:</label><input type=\"email\" required placeholder=\"name@company.com\">\n      <button type=\"submit\" class=\"btn\">Submit Inquiry</button>\n    </form>\n  </div>\n</body>\n</html>",
                "keyTakeaways": [
                    "type='email' and type='tel' trigger optimized mobile keyboards.",
                    "required prevents empty form submissions natively."
                ],
                "challenge": {
                    "question": "Which input type triggers the dedicated email keyboard on mobile devices?",
                    "options": ["type='text'", "type='email'", "type='mail'", "type='input'"],
                    "answer": 1,
                    "explanation": "type='email' provides mobile keyboards with @ and .com buttons."
                }
            },
            {
                "id": "html_seo_opengraph",
                "title": "SEO Meta Tags, OpenGraph & JSON-LD Schema",
                "readTime": "6 min read",
                "summary": "Make every webpage rank higher on Google and show rich preview cards on WhatsApp & LinkedIn.",
                "content": "<p class='lead'>Great code is invisible if Google and social platforms cannot understand what your page offers. Combining canonical tags, OpenGraph tags, and JSON-LD structured data turns plain links into high-click rich results.</p><div class='pro-tip-card'><div class='pro-tip-header'><span class='pro-badge'>🎯 SEO Pro Tip</span><strong>Title &amp; Description Sweet Spot</strong></div><p>Keep <code>&lt;title&gt;</code> under 60 characters and <code>meta description</code> under 155 characters with a clear benefit so Google never truncates your message.</p></div>",
                "code": "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"UTF-8\">\n  <title>Fast Business Websites | Infinite Creative</title>\n  <meta name=\"description\" content=\"High-converting, mobile-first business websites engineered for 100/100 SEO.\">\n  <link rel=\"canonical\" href=\"https://infiniteweb.dev/\">\n  <meta property=\"og:title\" content=\"Infinite Creative Web Design\">\n  <meta property=\"og:type\" content=\"website\">\n  <script type=\"application/ld+json\">\n  {\"@context\":\"https://schema.org\",\"@type\":\"Organization\",\"name\":\"Infinite Creative\",\"url\":\"https://infiniteweb.dev/\"}\n  </script>\n</head>\n<body style=\"background:#0b0f19;color:#fff;font-family:sans-serif;padding:20px;\">\n  <h2 style=\"color:#04AA6D;\">✅ SEO-Ready HTML Head</h2>\n  <p>Inspect the head tags above: Canonical + OpenGraph + JSON-LD Schema.</p>\n</body>\n</html>",
                "keyTakeaways": [
                    "Canonical URLs prevent duplicate-content penalties across query parameters.",
                    "OpenGraph (og:title, og:image) controls how your link looks on WhatsApp and Facebook.",
                    "JSON-LD structured data unlocks Google rich snippets."
                ],
                "challenge": {
                    "question": "Which HTML tag tells Google the single preferred URL for a page to prevent duplicate indexing?",
                    "options": ["<meta name='primary'>", "<link rel='canonical'>", "<a rel='master'>", "<base href='...'>"],
                    "answer": 1,
                    "explanation": "<link rel='canonical' href='...'> tells search engines the authoritative URL for a page."
                }
            }
        ],
        "css": [
            {
                "id": "css_flexbox",
                "title": "Mastering CSS Flexbox",
                "readTime": "5 min read",
                "summary": "Build flexible, responsive 1-dimensional layouts with intuitive alignment.",
                "content": "<p class='lead'>Flexbox is the modern industry standard for aligning navigation bars, hero layouts, button groups, and cards along a single axis.</p>",
                "code": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n  body { background: #0b0f19; font-family: sans-serif; padding: 20px; color: #fff; }\n  .flex-row { display: flex; justify-content: space-between; align-items: center; background: #1e293b; padding: 15px; border-radius: 8px; gap: 10px; }\n  .badge { background: #04AA6D; padding: 6px 12px; border-radius: 4px; font-weight: bold; }\n</style>\n</head>\n<body>\n  <div class=\"flex-row\">\n    <span>Brand Logo</span>\n    <span class=\"badge\">Flexbox Active</span>\n    <span>Contact Us</span>\n  </div>\n</body>\n</html>",
                "keyTakeaways": [
                    "justify-content controls main-axis spacing.",
                    "align-items controls vertical cross-axis alignment.",
                    "gap provides clean spacing between children."
                ],
                "challenge": {
                    "question": "Which CSS property adds clean uniform space between flex children?",
                    "options": ["margin-between", "gap", "spacing", "flex-margin"],
                    "answer": 1,
                    "explanation": "The 'gap' property sets spacing between items in both Flexbox and Grid."
                }
            },
            {
                "id": "css_grid",
                "title": "CSS Grid & Auto-Fit Responsive Cards",
                "readTime": "6 min read",
                "summary": "Create 2-dimensional layouts that automatically adapt to any screen size without media queries.",
                "content": "<p class='lead'>CSS Grid gives you full two-dimensional layout power across rows and columns simultaneously.</p>",
                "code": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n  body { background: #0b0f19; font-family: sans-serif; padding: 20px; color: #fff; }\n  .grid-box { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 15px; }\n  .card { background: #1e293b; border: 1px solid #334155; padding: 20px; border-radius: 8px; text-align: center; }\n</style>\n</head>\n<body>\n  <div class=\"grid-box\">\n    <div class=\"card\">Starter (5k)</div>\n    <div class=\"card\">Standard (10k)</div>\n    <div class=\"card\">Pro (20k)</div>\n  </div>\n</body>\n</html>",
                "keyTakeaways": [
                    "repeat(auto-fit, minmax(180px, 1fr)) makes grids self-responsive.",
                    "Grid coordinates rows and columns simultaneously."
                ],
                "challenge": {
                    "question": "What CSS Grid formula creates automatic wrapping columns without media queries?",
                    "options": [
                        "grid-columns: auto-wrap",
                        "repeat(auto-fit, minmax(200px, 1fr))",
                        "display: responsive-grid",
                        "columns: 100%"
                    ],
                    "answer": 1,
                    "explanation": "repeat(auto-fit, minmax(...)) dynamically fills available width with equal columns."
                }
            },
            {
                "id": "css_glassmorphism_dark_ui",
                "title": "Glassmorphism & Smooth Micro-Interactions",
                "readTime": "5 min read",
                "summary": "Craft premium frosted-glass UI cards and buttery hover transitions without hurting frame rates.",
                "content": "<p class='lead'>Subtle frosted glass panels paired with GPU-accelerated <code>transform</code> transitions make modern web apps feel crisp and expensive — without adding heavy JavaScript animation libraries.</p>",
                "code": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n  body { background: radial-gradient(circle at top left, #064e3b, #0b0f19 65%); min-height: 180px; font-family: sans-serif; color: #fff; display: grid; place-items: center; padding: 24px; }\n  .glass { background: rgba(255,255,255,0.06); backdrop-filter: blur(14px); border: 1px solid rgba(255,255,255,0.14); border-radius: 16px; padding: 22px 28px; transition: transform .25s ease, border-color .25s ease; max-width: 340px; }\n  .glass:hover { transform: translateY(-4px); border-color: #10b981; }\n</style>\n</head>\n<body>\n  <div class=\"glass\">\n    <h3 style=\"margin:0 0 8px;color:#34d399;\">✨ Frosted Glass Card</h3>\n    <p style=\"margin:0;color:#cbd5e1;font-size:14px;\">Hover me! Uses backdrop-filter + GPU transform for 60fps polish.</p>\n  </div>\n</body>\n</html>",
                "keyTakeaways": [
                    "Animate only transform and opacity to avoid expensive layout reflows.",
                    "Always pair backdrop-filter with a subtle translucent border for crisp edges."
                ],
                "challenge": {
                    "question": "Which two CSS properties can be animated at 60fps on the GPU without triggering layout reflows?",
                    "options": ["width and height", "top and left", "transform and opacity", "margin and padding"],
                    "answer": 2,
                    "explanation": "transform and opacity run on the compositor thread without recalculating page layout."
                }
            }
        ],
        "js": [
            {
                "id": "js_async_fetch",
                "title": "Async / Await & Fetch API",
                "readTime": "5 min read",
                "summary": "Learn how modern web applications load live data in the background without refreshing.",
                "content": "<p class='lead'>Modern web applications communicate with cloud databases and REST APIs using async / await and the native fetch() method.</p>",
                "code": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n  body { background: #0b0f19; font-family: sans-serif; color: #fff; padding: 20px; }\n  .btn { background: #04AA6D; color: white; padding: 10px 18px; border: none; border-radius: 6px; cursor: pointer; font-weight: bold; }\n  .box { margin-top: 15px; padding: 15px; background: #1e293b; border-left: 4px solid #04AA6D; border-radius: 6px; }\n</style>\n</head>\n<body>\n  <h3>Async Fetch Demonstration</h3>\n  <button class=\"btn\" onclick=\"loadData()\">Fetch Data</button>\n  <div class=\"box\" id=\"out\">Click button to fetch...</div>\n  <script>\n    async function loadData() {\n      const el = document.getElementById('out');\n      el.textContent = 'Fetching from server...';\n      await new Promise(r => setTimeout(r, 500));\n      el.innerHTML = '<strong>Data loaded successfully:</strong> Status 200 OK';\n    }\n  </script>\n</body>\n</html>",
                "keyTakeaways": [
                    "async / await makes asynchronous code readable and easy to debug.",
                    "Always wrap network calls in try...catch."
                ],
                "challenge": {
                    "question": "What keyword pauses function execution until a Promise resolves inside an async function?",
                    "options": ["pause", "wait", "await", "defer"],
                    "answer": 2,
                    "explanation": "The 'await' keyword waits for the Promise to complete and returns its resolved value."
                }
            },
            {
                "id": "js_live_search_debounce",
                "title": "Instant Live Search & Debouncing Pattern",
                "readTime": "6 min read",
                "summary": "Build lightning-fast search filters and stop unnecessary API calls using debouncing.",
                "content": "<p class='lead'>Every great web app has instant search. Filtering in-memory arrays feels instantaneous, and adding a 250ms debounce prevents hammering backend APIs on every single keystroke.</p>",
                "code": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n  body { background:#0b0f19; color:#fff; font-family:sans-serif; padding:20px; }\n  input { width:100%; max-width:320px; padding:10px 12px; border-radius:8px; border:1px solid #334155; background:#1e293b; color:#fff; }\n  ul { list-style:none; padding:0; margin-top:12px; max-width:320px; }\n  li { padding:8px 12px; background:#111827; border:1px solid #1f2937; margin-bottom:6px; border-radius:6px; }\n</style>\n</head>\n<body>\n  <input id=\"q\" placeholder=\"Type to filter tools (e.g. VAT, PDF, AI)...\">\n  <ul id=\"list\"></ul>\n  <script>\n    const items = ['UK VAT Calculator', 'AI Background Remover', 'PDF to Word', 'QR Code Generator', 'US Sales Tax'];\n    const list = document.getElementById('list');\n    const render = (val='') => {\n      const m = items.filter(x => x.toLowerCase().includes(val.toLowerCase()));\n      list.innerHTML = m.map(x => '<li>⚡ ' + x + '</li>').join('') || '<li>No matches</li>';\n    };\n    document.getElementById('q').addEventListener('input', e => render(e.target.value));\n    render();\n  </script>\n</body>\n</html>",
                "keyTakeaways": [
                    "Array.prototype.filter() creates a clean new array without mutating source data.",
                    "Debouncing waits until the user pauses typing before firing a network search request."
                ],
                "challenge": {
                    "question": "Why do developers debounce a search input connected to a remote API?",
                    "options": [
                        "To disable typing fast",
                        "To avoid firing an API request on every single keystroke",
                        "To encrypt the search query",
                        "To sort results alphabetically"
                    ],
                    "answer": 1,
                    "explanation": "Debouncing batches rapid keystrokes so the API is called only after the user briefly pauses."
                }
            }
        ],
        "python": [
            {
                "id": "py_basics",
                "title": "Python Data Structures & Automation",
                "readTime": "4 min read",
                "summary": "Discover lists, dictionaries, and list comprehensions for rapid automation.",
                "content": "<p class='lead'>Python is loved worldwide for its expressive, clean syntax and powerful standard library.</p>",
                "code": "# Python 3 Agency Automation Script\nprojects = [\n    {'client': 'Versells Lanka', 'budget': 60000, 'status': 'Completed'},\n    {'client': 'Centennial Leos', 'budget': 20000, 'status': 'Completed'}\n]\n\ntotal = sum(p['budget'] for p in projects)\nprint('=== Infinite Agency Performance ===')\nfor p in projects:\n    print(p['client'] + ': Rs. ' + str(p['budget']) + '/-')\nprint('Total: Rs. ' + str(total) + '/-')",
                "keyTakeaways": [
                    "List comprehensions provide clean 1-line filtering and aggregation.",
                    "Dictionaries store key-value associations efficiently."
                ],
                "challenge": {
                    "question": "What symbol starts a single-line comment in Python?",
                    "options": ["//", "#", "--", "/*"],
                    "answer": 1,
                    "explanation": "# marks the start of a comment in Python."
                }
            },
            {
                "id": "py_json_api_automation",
                "title": "Working with JSON & REST APIs in Python",
                "readTime": "5 min read",
                "summary": "Parse JSON payloads, clean messy data, and build automated scripts in under 15 lines of Python.",
                "content": "<p class='lead'>Almost every modern web service — from Stripe and Shopify to Google Analytics and Gemini AI — speaks JSON. Python's built-in <code>json</code> module turns API responses into native dictionaries effortlessly.</p>",
                "code": "import json\n\nraw_response = '{\"currency\":\"GBP\",\"net\":500,\"vat_rate\":0.20}'\ndata = json.loads(raw_response)\n\nvat = round(data['net'] * data['vat_rate'], 2)\ngross = data['net'] + vat\n\nreport = {'net': data['net'], 'vat': vat, 'gross': gross, 'currency': data['currency']}\nprint(json.dumps(report, indent=2))",
                "keyTakeaways": [
                    "json.loads() parses a JSON string into a Python dict; json.dumps() serializes it back.",
                    "Always use round(val, 2) or Decimal when working with financial currency figures."
                ],
                "challenge": {
                    "question": "Which Python function converts a JSON-formatted string into a Python dictionary?",
                    "options": ["json.dumps()", "json.loads()", "json.parse()", "json.to_dict()"],
                    "answer": 1,
                    "explanation": "json.loads() ('load string') decodes a JSON string into a Python dict or list."
                }
            }
        ],
        "sql": [
            {
                "id": "sql_queries",
                "title": "Advanced SELECT & Filtering Queries",
                "readTime": "4 min read",
                "summary": "Query relational databases with high-performance SQL filters and joins.",
                "content": "<p class='lead'>Structured Query Language (SQL) is the universal tool for managing data across MySQL, PostgreSQL, and SQLite.</p>",
                "code": "-- SQL Query: High-Value Projects Filter\nSELECT id, client_name, package_name, amount_lkr, created_at\nFROM client_orders\nWHERE status = 'Completed' AND amount_lkr >= 20000\nORDER BY amount_lkr DESC;",
                "keyTakeaways": [
                    "SELECT specifies which columns to retrieve.",
                    "WHERE filters rows based on criteria.",
                    "ORDER BY col DESC sorts descending."
                ],
                "challenge": {
                    "question": "Which clause sorts the result set in SQL?",
                    "options": ["SORT BY", "ORDER BY", "GROUP BY", "ARRANGE BY"],
                    "answer": 1,
                    "explanation": "ORDER BY is used to sort the result set."
                }
            },
            {
                "id": "sql_joins_aggregation",
                "title": "INNER JOIN, GROUP BY & Revenue Reports",
                "readTime": "6 min read",
                "summary": "Combine multiple relational tables and generate real-time business dashboards with SQL aggregation.",
                "content": "<p class='lead'>Real production databases split customers and orders into separate normalized tables. Mastering <code>INNER JOIN</code> and <code>GROUP BY</code> lets you answer real business questions in milliseconds.</p>",
                "code": "-- Revenue by Country Report\nSELECT c.country, COUNT(o.id) AS total_orders, SUM(o.amount_usd) AS revenue_usd\nFROM clients c\nINNER JOIN orders o ON o.client_id = c.id\nWHERE o.status = 'paid'\nGROUP BY c.country\nHAVING SUM(o.amount_usd) > 500\nORDER BY revenue_usd DESC;",
                "keyTakeaways": [
                    "INNER JOIN matches rows that exist in both tables on a shared key.",
                    "Use WHERE before grouping and HAVING to filter aggregated totals."
                ],
                "challenge": {
                    "question": "Which SQL clause filters groups AFTER a GROUP BY aggregation (such as SUM > 500)?",
                    "options": ["WHERE", "HAVING", "FILTER", "LIMIT"],
                    "answer": 1,
                    "explanation": "HAVING filters grouped aggregate results, whereas WHERE filters individual rows before grouping."
                }
            }
        ],
        "php": [
            {
                "id": "php_backend",
                "title": "Dynamic Templates & Match Expressions",
                "readTime": "4 min read",
                "summary": "Harness PHP to render dynamic web pages and handle backend business logic.",
                "content": "<p class='lead'>PHP powers dynamic websites, WordPress, and enterprise Laravel applications.</p>",
                "code": "<?php\n$brand = 'Infinite Creative Web Design';\n$budget = 20000;\n\n$tier = match (true) {\n    $budget >= 60000 => 'E-Commerce Online Store',\n    $budget >= 20000 => 'Corporate Professional',\n    default => 'Starter'\n};\n\necho \"<h1>$brand</h1>\";\necho \"<p>Budget: Rs. \" . number_format($budget) . \"/-</p>\";\necho \"<p>Recommended Tier: <strong>$tier</strong></p>\";\n?>",
                "keyTakeaways": [
                    "PHP 8 match expressions provide clean, type-safe condition branching.",
                    "Variables start with $."
                ],
                "challenge": {
                    "question": "How do variables begin in PHP?",
                    "options": ["@", "&", "$", "#"],
                    "answer": 2,
                    "explanation": "All PHP variables begin with a dollar sign ($)."
                }
            },
            {
                "id": "php_pdo_security",
                "title": "Stopping SQL Injection with PDO Prepared Statements",
                "readTime": "5 min read",
                "summary": "Write rock-solid, injection-proof PHP database queries using parameterized PDO statements.",
                "content": "<p class='lead'>Never concatenate user input directly into SQL strings. PHP's PDO prepared statements separate SQL syntax from user values so attackers can never hijack your database.</p>",
                "code": "<?php\n$stmt = $pdo->prepare('SELECT id, name, email FROM users WHERE email = :email LIMIT 1');\n$stmt->execute(['email' => trim($_POST['email'] ?? '')]);\n$user = $stmt->fetch(PDO::FETCH_ASSOC);\n\nif ($user) {\n    echo 'Welcome back, ' . htmlspecialchars($user['name'], ENT_QUOTES, 'UTF-8');\n}\n?>",
                "keyTakeaways": [
                    "Prepared statements bind user input safely as parameters, eliminating SQL injection.",
                    "Always escape HTML output with htmlspecialchars() to prevent XSS attacks."
                ],
                "challenge": {
                    "question": "Why should you always use PDO prepared statements instead of string concatenation in SQL queries?",
                    "options": [
                        "They make the font bigger",
                        "They prevent SQL injection by separating SQL logic from user data",
                        "They disable HTTPS",
                        "They compress images"
                    ],
                    "answer": 1,
                    "explanation": "Prepared statements send query structure and data separately so user input can never execute as SQL."
                }
            }
        ],
        "react": [
            {
                "id": "react_hooks",
                "title": "State Management with useState & Props",
                "readTime": "5 min read",
                "summary": "Build reactive components with declarative JSX and React Hooks.",
                "content": "<p class='lead'>React empowers developers to build modular, component-driven User Interfaces with fast Virtual DOM updates.</p>",
                "code": "import React, { useState } from 'react';\n\nfunction App() {\n  const [count, setCount] = useState(0);\n  return (\n    <div style={{ padding: '20px', background: '#0b0f19', color: '#fff', borderRadius: '8px' }}>\n      <h3 style={{ color: '#04AA6D' }}>Infinite React Hook</h3>\n      <p>Clicked: <strong>{count}</strong> times</p>\n      <button onClick={() => setCount(count + 1)} style={{ padding: '8px 16px', background: '#04AA6D', color: '#fff', border: 'none', borderRadius: '4px' }}>\n        Increment\n      </button>\n    </div>\n  );\n}\nexport default App;",
                "keyTakeaways": [
                    "useState manages reactive state in functional components.",
                    "JSX combines HTML-like markup directly inside JavaScript."
                ],
                "challenge": {
                    "question": "Which React Hook initializes and updates component state?",
                    "options": ["useEffect", "useState", "useRef", "useMemo"],
                    "answer": 1,
                    "explanation": "useState is the core hook for managing component state."
                }
            },
            {
                "id": "react_useeffect_cleanup",
                "title": "Side Effects, API Fetching & Cleanup with useEffect",
                "readTime": "6 min read",
                "summary": "Avoid infinite re-renders and memory leaks by mastering dependency arrays and cleanup functions.",
                "content": "<p class='lead'><code>useEffect</code> synchronizes your React component with external systems like REST APIs, timers, and WebSockets. Passing the right dependency array prevents accidental infinite loops.</p>",
                "code": "import React, { useState, useEffect } from 'react';\n\nfunction LiveClock() {\n  const [time, setTime] = useState(new Date().toLocaleTimeString());\n  useEffect(() => {\n    const id = setInterval(() => setTime(new Date().toLocaleTimeString()), 1000);\n    return () => clearInterval(id); // Cleanup prevents memory leaks\n  }, []);\n  return <p>Live Studio Time: <strong>{time}</strong></p>;\n}",
                "keyTakeaways": [
                    "An empty dependency array [] runs the effect once on mount.",
                    "Returning a cleanup function stops timers or subscriptions when the component unmounts."
                ],
                "challenge": {
                    "question": "What does passing an empty dependency array [] to useEffect do?",
                    "options": [
                        "Runs the effect on every single render",
                        "Runs the effect only once after the initial mount",
                        "Disables the component",
                        "Deletes component state"
                    ],
                    "answer": 1,
                    "explanation": "An empty dependency array [] tells React to run the effect only once when the component mounts."
                }
            }
        ],
        "git": [
            {
                "id": "git_workflow",
                "title": "Branching, Committing & GitHub Deployment",
                "readTime": "4 min read",
                "summary": "Master team collaboration, branching, and automated deployments with Git.",
                "content": "<p class='lead'>Git is the industry standard for tracking code changes, collaborating across teams, and triggering automated CI/CD deployments.</p>",
                "code": "# The Professional Git Workflow\n\n# 1. Create feature branch\ngit checkout -b feature/interactive-tutorials\n\n# 2. Stage changes\ngit add .\n\n# 3. Create descriptive commit\ngit commit -m \"feat(academy): add automated lessons publisher\"\n\n# 4. Push to remote\ngit push origin feature/interactive-tutorials",
                "keyTakeaways": [
                    "Use feature branches to keep main clean and stable.",
                    "Write clear conventional commit messages."
                ],
                "challenge": {
                    "question": "Which command creates and switches to a new Git branch simultaneously?",
                    "options": ["git branch new", "git checkout -b branch-name", "git switch create", "git make branch"],
                    "answer": 1,
                    "explanation": "git checkout -b <name> creates and immediately checks out the new branch."
                }
            },
            {
                "id": "git_safe_rollback",
                "title": "Safe Undo: git revert vs git reset Explained",
                "readTime": "5 min read",
                "summary": "Learn how to undo a broken production deploy cleanly without rewriting shared team history.",
                "content": "<p class='lead'>Every developer eventually pushes a bug. Knowing when to use <code>git revert</code> (safe on shared branches) instead of <code>git reset --hard</code> (rewrites history) saves entire teams from merge disasters.</p>",
                "code": "# Safe Production Rollback (keeps history intact)\ngit log --oneline -n 5\ngit revert <bad-commit-hash>\ngit push origin main\n\n# Inspect uncommitted changes before staging\ngit status\ngit diff --stat",
                "keyTakeaways": [
                    "git revert creates a new inverse commit — safe for main and shared branches.",
                    "Avoid force-pushing rewritten history to main."
                ],
                "challenge": {
                    "question": "Which Git command safely undoes a commit on a shared main branch without rewriting history?",
                    "options": ["git reset --hard HEAD~1", "git revert <commit>", "git delete <commit>", "git push --force"],
                    "answer": 1,
                    "explanation": "git revert creates a brand-new commit that cleanly reverses the target commit while preserving history."
                }
            }
        ]
    }

def load_existing_lessons(js_path):
    """Preserve previously AI-published lessons already saved in data/w3-tutorials.js."""
    if not os.path.exists(js_path):
        return {}
    try:
        raw = open(js_path, 'r', encoding='utf-8').read()
        m = re.search(r'window\.ACADEMY_COURSES\s*=\s*(\{.*?\n\});', raw, re.S)
        if not m:
            return {}
        data = json.loads(m.group(1))
        existing = {}
        for track_key, track_obj in data.items():
            lessons = []
            for sec in track_obj.get('sections', []):
                lessons.extend(sec.get('lessons', []))
            existing[track_key] = lessons
        return existing
    except Exception:
        return {}


def generate_gemini_lesson(track_key, track_name, existing_titles):
    """
    When GEMINI_API_KEY is set in GitHub Secrets, generates 1 brand-new,
    original, human-style interactive coding tutorial with live code + quiz.
    """
    api_key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not api_key:
        print("INFO: GEMINI_API_KEY not set — keeping curated interactive tutorials.")
        return None

    existing_str = "\n".join(f"- {t}" for t in existing_titles)
    is_web_preview = track_key in ("html", "css", "js")
    code_hint = (
        "Complete self-contained dark-themed HTML document (<!DOCTYPE html>...) that renders a clean interactive preview in an iframe."
        if is_web_preview
        else f"Clean, practical, real-world {track_name} code snippet (10-22 lines) with helpful comments."
    )

    prompt = f"""You are a senior software engineer & coding mentor at Infinite Creative Academy (https://infiniteweb.dev).
Create ONE brand-new, engaging, human-style interactive coding tutorial for the **{track_name}** track.

Do NOT repeat any of these existing lessons:
{existing_str}

Return ONLY valid JSON with these exact keys:
- "title": short practical lesson title (under 60 chars)
- "readTime": e.g. "5 min read"
- "summary": 1-sentence practical summary (under 140 chars)
- "content": clean HTML (<p class='lead'>...</p> plus a <div class='pro-tip-card'><div class='pro-tip-header'><span class='pro-badge'>💡 Agency Pro Tip</span><strong>...</strong></div><p>...</p></div>). Sound like a real human engineer, no AI clichés.
- "code": {code_hint}
- "keyTakeaways": array of 2-3 concise bullet strings
- "challenge": object with "question" (string), "options" (array of 4 strings), "answer" (integer 0-3), "explanation" (string)
"""

    api_key = api_key.strip().strip('"').strip("'")
    payload_bytes = json.dumps({
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 8192,
            "responseMimeType": "application/json"
        }
    }).encode("utf-8")

    # Auto-discover active Gemini Flash models for this key
    models = ["gemini-flash-latest", "gemini-3-flash-preview", "gemini-3.0-flash", "gemini-2.5-flash"]
    try:
        mreq = urllib.request.Request(
            "https://generativelanguage.googleapis.com/v1beta/models?pageSize=50",
            headers={"x-goog-api-key": api_key},
            method="GET",
        )
        with urllib.request.urlopen(mreq, timeout=20) as mresp:
            mdata = json.loads(mresp.read().decode("utf-8"))
        disc = [
            m.get("name", "").replace("models/", "")
            for m in mdata.get("models", [])
            if "generateContent" in m.get("supportedGenerationMethods", [])
            and "gemini" in m.get("name", "") and "flash" in m.get("name", "")
            and not any(x in m.get("name", "") for x in ("tts", "image", "audio"))
        ]
        disc.sort(reverse=True)
        models = list(dict.fromkeys(disc + models))[:6]
    except Exception:
        pass

    endpoints = [
        (
            f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
            {"Content-Type": "application/json", "x-goog-api-key": api_key},
        )
        for m in models
    ]

    try:
        lesson = None
        last_err = None
        for url, headers in endpoints:
            try:
                req = urllib.request.Request(url, data=payload_bytes, headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=90) as resp:
                    raw = json.loads(resp.read().decode("utf-8"))
                parts = raw["candidates"][0]["content"]["parts"]
                text = ""
                for p in parts:
                    if "text" in p and not p.get("thought"):
                        text = p["text"].strip()
                if not text and parts:
                    text = parts[-1].get("text", "").strip()
                text = re.sub(r"^```(?:json)?\s*", "", text)
                text = re.sub(r"\s*```$", "", text)
                lesson = json.loads(text)
                break
            except urllib.error.HTTPError as exc:
                err_body = exc.read().decode("utf-8", errors="replace")[:240]
                print(f"DEBUG: Tutorial endpoint HTTP {exc.code}: {err_body}")
                last_err = f"HTTP {exc.code}: {err_body}"
            except Exception as exc:
                last_err = exc
        if lesson is None:
            raise RuntimeError(f"All Gemini endpoints failed: {last_err}")

        # Strict schema validation so tutorials.html can never break
        ch = lesson.get("challenge", {})
        if (
            not lesson.get("title")
            or not lesson.get("content")
            or not lesson.get("code")
            or not isinstance(lesson.get("keyTakeaways"), list)
            or not isinstance(ch.get("options"), list)
            or len(ch.get("options", [])) != 4
            or not isinstance(ch.get("answer"), int)
            or not (0 <= ch["answer"] <= 3)
        ):
            print("WARN: Generated tutorial failed schema validation; skipping.")
            return None

        slug = re.sub(r'[^a-z0-9]+', '_', lesson['title'].lower()).strip('_')[:32]
        lesson["id"] = f"{track_key}_ai_{slug}_{datetime.now(timezone.utc).strftime('%Y%m%d')}"
        return lesson
    except Exception as exc:
        print(f"WARN: Gemini tutorial generation skipped ({exc})")
        return None


def sync_tutorials():
    js_path = os.path.join(os.getcwd(), 'data', 'w3-tutorials.js')
    curriculum = build_curriculum()
    existing_by_track = load_existing_lessons(js_path)

    courses_meta = {
        "html": {"name": "HTML5", "icon": "🌐", "tagline": "Modern Web Structure & Semantics", "badge": "Frontend Core", "color": "#04AA6D"},
        "css": {"name": "CSS3", "icon": "🎨", "tagline": "Modern UI Engineering & Responsive Layouts", "badge": "Styling & Motion", "color": "#264DE4"},
        "js": {"name": "JavaScript", "icon": "⚡", "tagline": "Dynamic Frontend Engineering & Async APIs", "badge": "Programming", "color": "#F7DF1E"},
        "python": {"name": "Python", "icon": "🐍", "tagline": "Clean Scripting, AI & Data Science", "badge": "Backend & AI", "color": "#3776AB"},
        "sql": {"name": "SQL", "icon": "🗄️", "tagline": "Database Querying & Relational Architecture", "badge": "Database", "color": "#00758F"},
        "php": {"name": "PHP", "icon": "🐘", "tagline": "Modern Server-Side Architecture & APIs", "badge": "Backend", "color": "#777BB4"},
        "react": {"name": "React", "icon": "⚛️", "tagline": "Component Architecture & Reactive State", "badge": "Frontend UI", "color": "#61DAFB"},
        "git": {"name": "Git", "icon": "🌿", "tagline": "Distributed Version Control & GitHub Workflows", "badge": "DevOps", "color": "#F05032"}
    }

    # Merge curated base lessons + any previously AI-generated lessons
    merged = {}
    for track_key in courses_meta:
        base = list(curriculum.get(track_key, []))
        seen_ids = {l['id'] for l in base}
        for prev in existing_by_track.get(track_key, []):
            if prev.get('id') and prev['id'] not in seen_ids:
                base.append(prev)
                seen_ids.add(prev['id'])
        merged[track_key] = base[:12]

    # Auto-publish 1 fresh lesson into the track with the fewest lessons (when GEMINI_API_KEY is set)
    target_track = min(courses_meta.keys(), key=lambda k: len(merged[k]))
    if len(merged[target_track]) < 12:
        new_lesson = generate_gemini_lesson(
            target_track,
            courses_meta[target_track]["name"],
            [l["title"] for l in merged[target_track]]
        )
        if new_lesson and new_lesson["id"] not in {l["id"] for l in merged[target_track]}:
            merged[target_track].append(new_lesson)
            print(f"PUBLISHED NEW TUTORIAL ({target_track.upper()}): {new_lesson['title']}")

    full_academy_data = {}
    for track_key, meta in courses_meta.items():
        lessons = merged.get(track_key, [])
        full_academy_data[track_key] = {
            "name": meta["name"],
            "icon": meta["icon"],
            "tagline": meta["tagline"],
            "badge": meta["badge"],
            "color": meta["color"],
            "sections": [
                {
                    "title": f"1. {meta['name']} Master Curriculum",
                    "lessons": lessons
                }
            ]
        }

    js_content = f"""// Infinite Academy — Bespoke Developer Hub & Tutorials Engine
// Original Creative Curriculum by Infinite Creative Web Design
// Auto-generated and synchronized by Autonomous AI Lesson Bot

window.ACADEMY_COURSES = {json.dumps(full_academy_data, indent=2)};
window.W3_TUTORIALS = window.ACADEMY_COURSES;
"""
    with open(js_path, 'w', encoding='utf-8') as f:
        f.write(js_content)

    total = sum(len(v["sections"][0]["lessons"]) for v in full_academy_data.values())
    print(f"SUCCESS: Synchronized {len(full_academy_data)} programming tracks ({total} interactive lessons)!")

if __name__ == '__main__':
    sync_tutorials()
