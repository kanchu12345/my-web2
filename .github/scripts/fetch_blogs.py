#!/usr/bin/env python3
"""
Infinite Creative — Daily World News, Tech & Editorial Auto-Publisher
=====================================================================
100% Original, AdSense-Safe World News & Analysis Engine (Zero third-party copying).

Dedicated Sections (matching the World News & AI Predictions topic map):
  - World Politics        - Climate & Hazards
  - AI & Tech             - Science & Space
  - Economy & Markets     - Defense & Aerospace
  - Crypto & Markets      - Cybersecurity
  - Sport                 - Vehicles & EVs
  - Entertainment & Gaming
  - Web Design

Verifiable Yes/No probability predictions live separately on predictions.html;
this blog publishes timely, factual World News & Live Analysis briefings.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from io import BytesIO

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

OUTPUT_FILE = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../data/blogs.json")
)
MAX_ARTICLES = 36

CATEGORY_IMAGES = {
    "World Politics": ["images/blogs/world-politics.webp", "images/blogs/world-summit.webp", "images/blogs/world-trade.webp"],
    "Climate & Hazards": ["images/blogs/climate-weather.webp", "images/blogs/climate-monsoon.webp", "images/blogs/seismic-hazards.webp"],
    "AI & Tech": ["images/blogs/ai-forecast.webp", "images/blogs/ai-robotics.webp", "images/blogs/ai-privacy.webp"],
    "Science & Space": ["images/blogs/tech-forecast.webp", "images/blogs/tech-chips.webp", "images/blogs/tech-speed.webp"],
    "Economy & Markets": ["images/blogs/finance-tools.webp", "images/blogs/finance-property.webp", "images/blogs/finance-global.webp"],
    "Defense & Aerospace": ["images/blogs/defense-aerospace.webp", "images/blogs/defense-jet.webp", "images/blogs/defense-radar.webp"],
    "Crypto & Markets": ["images/blogs/finance-global.webp", "images/blogs/tech-chips.webp", "images/blogs/finance-tools.webp"],
    "Cybersecurity": ["images/blogs/defense-radar.webp", "images/blogs/ai-privacy.webp", "images/blogs/tech-speed.webp"],
    "Sport": ["images/blogs/world-summit.webp", "images/blogs/vehicles-supercar.webp", "images/blogs/world-trade.webp"],
    "Vehicles & EVs": ["images/blogs/vehicles-ev.webp", "images/blogs/vehicles-supercar.webp", "images/blogs/vehicles-battery.webp"],
    "Entertainment & Gaming": ["images/blogs/web-ui-design.webp", "images/blogs/ai-robotics.webp", "images/blogs/vehicles-supercar.webp"],
    "Sri Lanka & World": ["images/blogs/world-trade.webp", "images/blogs/world-summit.webp", "images/blogs/world-politics.webp"],
    "Global Threats & Hazards": ["images/blogs/seismic-hazards.webp", "images/blogs/climate-monsoon.webp", "images/blogs/defense-radar.webp"],
    "Web Design": ["images/blogs/web-design.webp", "images/blogs/web-ui-design.webp", "images/blogs/web-studio.webp"],
}

CATEGORIES = list(CATEGORY_IMAGES.keys())

CURATED_ORIGINAL_ARTICLES = [
    # ── 1. AI FORECAST ───────────────────────────────────────────────────────
    {
        "id": "ic_predict_ai_2027_2030_jobs_agents",
        "title": "2027–2030 AI Predictions: 5 Bold Shifts That Will Redefine Jobs, Coding & Smartphones",
        "category": "AI & Tech",
        "date": "Dec 27, 2026",
        "description": "Our 2027–2030 AI Prediction Scorecard: probability ratings for autonomous coding teams, AI-native smartphones, humanoid factory workers, and what skills surge in value.",
        "image": "images/blogs/ai-forecast.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Everyone talks about AI, yet most people still judge it by what chatbots could do two years ago. Based on current hardware orders, model-training roadmaps, and enterprise spending, here is our structured <strong>2027–2030 AI Prediction Scorecard</strong> — with realistic probability ratings.</p>
<h2>The 2027–2030 Prediction Scorecard</h2>
<ul>
  <li><strong>85% Probability (2027) — One-Person AI-Powered Agencies Go Mainstream:</strong> Solo founders using multi-agent coding, design, and analytics pipelines routinely out-ship 10-person legacy teams.</li>
  <li><strong>80% Probability (2027–2028) — Apps Shrink Behind OS-Level AI Agents:</strong> Instead of tapping through 6 menus to book travel or reconcile invoices, users give one voice/text goal and the OS agent completes it across apps.</li>
  <li><strong>65% Probability (2028–2029) — Humanoid Robots Enter Commercial Logistics:</strong> Major warehouses and auto plants deploy fleets of general-purpose bipedal robots on repetitive night shifts.</li>
  <li><strong>40% Wildcard (2029–2030) — First AI-Discovered Blockbuster Drug Reaches Approval:</strong> End-to-end AI molecular design cuts early clinical discovery timelines in half.</li>
</ul>
<h2>Who Wins &amp; How to Prepare</h2>
<p>Purely repetitive digital work faces rapid price compression, while <strong>system architects, brand builders, and human-verified niche tools</strong> grow more valuable than ever. Start using fast, privacy-first browser AI tools today in our <a href="tools/index.html" style="color:#04AA6D;font-weight:700;">Free AI &amp; Business Tools Hub</a>.</p>"""
    },
    {
        "id": "ic_ai_agents_forecast_2026_2028",
        "title": "AI Forecast 2026–2028: From Chatbots to Autonomous Multi-Agent Workflows",
        "category": "AI & Tech",
        "date": "Dec 27, 2026",
        "description": "Why the next 24 months of artificial intelligence aren't about bigger chat boxes — they are about autonomous agents that plan, verify, and execute real work.",
        "image": "images/blogs/ai-forecast.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Over the last two years, most businesses treated AI like a smarter search bar: type a prompt, copy the paragraph, paste it into an email. Between 2026 and 2028, that model is quietly being replaced by <strong>agentic workflows</strong> — AI systems that browse tools, verify numbers, write code, and finish multi-step tasks end-to-end.</p>
<h2>3 Shifts Shaping the 2026–2028 AI Landscape</h2>
<ul>
  <li><strong>On-Device Small Models:</strong> Laptops and smartphones now run fast 3B–12B parameter models locally with zero cloud latency and full data privacy.</li>
  <li><strong>Reasoning &amp; Verification Loops:</strong> Modern models spend extra compute double-checking code, math, and citations before replying, slashing hallucination rates in finance and engineering.</li>
  <li><strong>Humanoid &amp; Warehouse Robotics:</strong> Vision-language-action models are moving out of research demos into real logistics hubs and factory assembly lines.</li>
</ul>
<h2>What Businesses Should Do Right Now</h2>
<p>Don't wait for "perfect AGI." Start automating repetitive document, image, and calculation workflows today. Explore our zero-upload browser AI utilities like the <a href="tools/ai-background-remover.html" style="color:#04AA6D;font-weight:700;">AI Background Remover</a> and <a href="tools/ai-text-summariser.html" style="color:#04AA6D;font-weight:700;">AI Text Summariser</a>.</p>"""
    },
    {
        "id": "ic_bg_remover_privacy_2026",
        "title": "Why You Should Never Upload Private Photos to Random AI Background Removers",
        "category": "AI & Tech",
        "date": "Dec 25, 2026",
        "description": "How on-device WebAssembly AI keeps your product photos, IDs, and portraits 100% private inside your browser without touching remote servers.",
        "image": "images/blogs/ai-privacy.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Every day, millions of e-commerce sellers and designers drag unreleased product prototypes and personal portraits into random "free background remover" sites — never checking where those files are stored.</p>
<h2>How On-Device Browser AI Solves Privacy</h2>
<p>Thanks to <strong>WebAssembly (WASM)</strong> and modern browser GPU acceleration, AI segmentation models now run directly inside Chrome, Edge, or Safari on your own device. Your image bytes never leave your computer.</p>
<ul>
  <li><strong>Zero Server Uploads:</strong> Safe for confidential client work and personal portraits.</li>
  <li><strong>Full HD Transparent PNG:</strong> No watermarks or blurry low-res previews.</li>
</ul>
<p>Try our <a href="tools/ai-background-remover.html" style="color:#04AA6D;font-weight:700;">100% Private AI Background Remover</a> or extract text locally with our <a href="tools/ai-image-to-text-ocr.html" style="color:#04AA6D;font-weight:700;">AI Image-to-Text OCR Tool</a>.</p>"""
    },

    # ── 2. TECH FORECAST ─────────────────────────────────────────────────────
    {
        "id": "ic_predict_tech_2027_2030_hardware",
        "title": "2027–2030 Tech Predictions: Goodbye Chargers? Solid-State Phones, Smart Glasses & 6G Trials",
        "category": "Science & Space",
        "date": "Dec 27, 2026",
        "description": "What consumer and enterprise technology will actually look like by 2030: silicon-carbon 4-day phone batteries, lightweight AR glasses, and satellite-to-phone connectivity.",
        "image": "images/blogs/tech-forecast.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Smartphone innovation felt stuck for half a decade, but breakthroughs in battery chemistry, micro-OLED optics, and low-earth-orbit satellites are about to unlock the biggest consumer hardware cycle since 2010.</p>
<h2>2027–2030 Consumer Tech Prediction Scorecard</h2>
<ul>
  <li><strong>90% Probability (2027) — 7,000mAh+ Silicon-Carbon Phone Batteries:</strong> Ultra-thin phones delivering 2.5 to 3 full days of heavy use become standard across flagship and mid-range models.</li>
  <li><strong>80% Probability (2027–2028) — Direct Satellite Messaging &amp; Voice Everywhere:</strong> Dead zones disappear as standard 5G phones connect directly to LEO satellites for emergency and rural coverage.</li>
  <li><strong>65% Probability (2028–2029) — Lightweight Everyday AR Smart Glasses:</strong> Under-45g glasses with live translation, navigation arrows, and subtle notifications begin replacing smartwatches for early adopters.</li>
  <li><strong>55% Probability (2030) — Early 6G &amp; Photonic Home Routers:</strong> Multi-gigabit ultra-low-latency wireless meshes turn cloud gaming and spatial video calls into lag-free everyday utilities.</li>
</ul>
<h2>Signals to Watch Next</h2>
<p>Watch flagship battery density announcements and micro-LED yield rates over the next 12 months — those two metrics will decide how fast AR glasses drop under $499.</p>"""
    },
    {
        "id": "ic_tech_forecast_2nm_quantum_2027",
        "title": "Tech Forecast 2027: 2nm AI Silicon, Glass Substrates & Practical Quantum Milestones",
        "category": "Science & Space",
        "date": "Dec 27, 2026",
        "description": "A clear look at the hardware breakthroughs powering the next decade: 2nm gate-all-around chips, optical interconnects, and error-corrected quantum processors.",
        "image": "images/blogs/tech-forecast.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Software gets the headlines, but hardware sets the speed limit. Heading into 2027, three semiconductor and computing breakthroughs are redefining how fast — and how cheaply — the world computes.</p>
<h2>1. 2nm Gate-All-Around (GAA) Chips Go Mainstream</h2>
<p>Moving from FinFET to Gate-All-Around nanosheet transistors delivers roughly 15% higher performance at the same power — or up to 30% lower power draw for laptops, phones, and edge AI servers.</p>
<h2>2. Silicon Photonics &amp; Glass Core Substrates</h2>
<p>Copper wires inside massive AI data centers are hitting thermal walls. Optical interconnects that move data using pulses of light instead of electrons are cutting rack energy consumption dramatically.</p>
<h2>3. Error-Corrected Logical Qubits</h2>
<p>Rather than chasing raw noisy qubit counts, leading labs are now demonstrating logical qubits whose error rates actually drop as you scale them — unlocking early chemistry, battery-material, and logistics simulations.</p>
<p>Need fast, modern web software built for today's hardware? Check our <a href="services.html" style="color:#04AA6D;font-weight:700;">Web Engineering Services</a>.</p>"""
    },
    {
        "id": "ic_pagespeed_zero_cls_case_study",
        "title": "How We Hit 100/100 SEO & 0.000 Layout Shift (CLS) on a Live Production Site",
        "category": "Science & Space",
        "date": "Dec 23, 2026",
        "description": "A real-world engineering walkthrough of the exact fixes that eliminated 760ms render-blocking fonts, dropped CLS from 0.273 to 0.000, and pushed SEO to 100/100.",
        "image": "images/blogs/web-design.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>When we audited our own production site with Google Lighthouse, three silent bottlenecks stood out: render-blocking Google Fonts (760ms), hero layout shift (0.273 CLS), and slow third-party thumbnail previews.</p>
<h2>The Exact Fixes That Worked</h2>
<ul>
  <li><strong>Deferred Font Loading:</strong> Switched Google Fonts to <code>rel="preload" as="style"</code> with <code>display=swap</code>.</li>
  <li><strong>Zero Layout Shift (0.000 CLS):</strong> Rendered the hero immediately on first paint and locked explicit <code>width</code> and <code>height</code> on every image.</li>
  <li><strong>Local WebP Compression:</strong> Replaced external thumbnail APIs with locally optimized WebP assets — try our <a href="tools/image-compressor.html" style="color:#04AA6D;font-weight:700;">Free Image Compressor &amp; WebP Converter</a>.</li>
</ul>"""
    },

    # ── 3. WORLD POLITICS ────────────────────────────────────────────────────
    {
        "id": "ic_predict_world_politics_2027_2030",
        "title": "2027–2030 World Politics Predictions: 4 Global Power Shifts Reshaping Trade & Currencies",
        "category": "World Politics",
        "date": "Dec 27, 2026",
        "description": "An objective geopolitical forecast for 2027–2030: sovereign AI blocs, India-ASEAN-Gulf trade corridors, digital central bank settlement, and energy-rich winners.",
        "image": "images/blogs/world-politics.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>The global order of 2030 will look noticeably more multi-polar than the one businesses planned around in 2015. Rather than one single superpower setting trade rules, overlapping regional tech and energy alliances are taking shape.</p>
<h2>2027–2030 Geopolitical Prediction Scorecard</h2>
<ul>
  <li><strong>85% Probability (2027–2028) — Regional Tech &amp; AI Blocs Solidify:</strong> Export controls on advanced chips and AI models push the EU, UK, India, and Gulf states to fund sovereign data centers and domestic cloud standards.</li>
  <li><strong>80% Probability (2027–2029) — Indian Ocean &amp; Gulf Trade Corridors Surge:</strong> Rapid port digitization across India, Sri Lanka, UAE, and ASEAN makes the Indo-Pacific corridor the fastest-growing logistics lane on Earth.</li>
  <li><strong>70% Probability (2028–2030) — Instant Cross-Border Settlement Networks:</strong> Bilateral fast-payment links (like UPI/Pix-style rails) cut international B2B transfer fees and settlement delays from days to seconds.</li>
  <li><strong>50% Watch Scenario (2028–2030) — Nuclear &amp; Solar Energy Exporters Gain Diplomatic Clout:</strong> Nations that generate cheap, reliable baseload power win the next wave of AI infrastructure and green-steel manufacturing.</li>
</ul>
<h2>What Global Freelancers &amp; Exporters Should Watch</h2>
<p>Diversifying clients across multiple Tier-1 economies (UK, US, Australia, Canada) shields digital businesses from single-market tariff or currency shocks.</p>"""
    },
    {
        "id": "ic_world_politics_trade_forecast_2027",
        "title": "World Politics Forecast 2027: AI Semiconductor Alliances, Tariffs & Multi-Polar Trade",
        "category": "World Politics",
        "date": "Dec 27, 2026",
        "description": "An objective geopolitical briefing on how semiconductor supply chains, regional trade corridors, and digital sovereignty laws are reshaping global diplomacy.",
        "image": "images/blogs/world-politics.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Geopolitics in the late 2020s is no longer driven purely by oil pipelines — it is increasingly defined by <strong>compute, rare-earth minerals, subsea fiber cables, and regional trade corridors</strong>.</p>
<h2>Key Geopolitical Trends to Watch in 2027</h2>
<ul>
  <li><strong>Friend-Shoring &amp; Regional Manufacturing:</strong> Major economies across North America, Europe, India, and Southeast Asia continue diversifying electronics and pharmaceutical supply chains to reduce single-country bottlenecks.</li>
  <li><strong>Sovereign AI &amp; Data Borders:</strong> Governments in the EU, UK, Middle East, and Asia are investing in national AI cloud infrastructure and strict cross-border data compliance frameworks.</li>
  <li><strong>Middle-Power Diplomacy:</strong> Emerging economies in South Asia, ASEAN, and the Gulf are playing a decisive balancing role as trade bridges between competing economic blocs.</li>
</ul>
<h2>Why Global Businesses Care</h2>
<p>Tariff shifts and currency swings directly affect cross-border invoicing, SaaS pricing, and shipping margins. If you invoice clients in the UK, US, Australia, or Canada, keep your tax calculations accurate with our <a href="tools/index.html" style="color:#04AA6D;font-weight:700;">Global Business &amp; Tax Tools Hub</a>.</p>"""
    },
    {
        "id": "ic_world_energy_maritime_corridors_2027",
        "title": "Global Trade & Energy Diplomacy: Why Critical Minerals & Maritime Routes Decide 2027 Growth",
        "category": "World Politics",
        "date": "Dec 24, 2026",
        "description": "From lithium and copper supply agreements to Indian Ocean shipping lanes — how energy transition politics is redrawing global economic partnerships.",
        "image": "images/blogs/world-trade.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>As electric grids, AI data centers, and EV factories expand worldwide, access to <strong>copper, lithium, cobalt, and grid-scale energy</strong> has become one of the central themes of international diplomacy.</p>
<h2>Three Strategic Forces in Global Trade</h2>
<ul>
  <li><strong>Grid Power as Economic Leverage:</strong> Countries with abundant low-cost nuclear, hydro, and solar capacity are attracting billions in data center and manufacturing investment.</li>
  <li><strong>Maritime Chokepoint Resilience:</strong> Shipping alliances are investing heavily in port automation across the Indian Ocean, Red Sea alternatives, and trans-Pacific hubs to buffer freight rates.</li>
  <li><strong>Digital Trade Agreements:</strong> New bilateral treaties increasingly focus on zero-tariff digital services, cross-border payments, and remote software exports.</li>
</ul>"""
    },

    # ── 4. DEFENSE & AEROSPACE ───────────────────────────────────────────────
    {
        "id": "ic_predict_defense_aerospace_2027_2030",
        "title": "2027–2030 Defense & Aerospace Predictions: AI Wingmen, Laser Counter-UAVs & Space Mesh",
        "category": "Defense & Aerospace",
        "date": "Dec 27, 2026",
        "description": "How global defense budgets are shifting from legacy hardware to autonomous aerospace wingmen, directed-energy drone shields, and jam-proof quantum navigation by 2030.",
        "image": "images/blogs/defense-aerospace.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Defense and aerospace engineering is pivoting faster than at any point since the Jet Age. Across NATO, Indo-Pacific allies, and major aerospace contractors, procurement dollars are moving from small fleets of ultra-expensive platforms toward smart, networked, software-upgradable systems.</p>
<h2>2027–2030 Defense &amp; Aerospace Prediction Scorecard</h2>
<ul>
  <li><strong>85% Probability (2027–2028) — High-Energy Laser Counter-Drone Shields:</strong> Naval vessels and critical airports adopt solid-state laser defense prototypes that neutralize rogue commercial drones for pennies per shot instead of million-dollar interceptors.</li>
  <li><strong>80% Probability (2028–2029) — First Operational Autonomous Wingman Squadrons:</strong> Uncrewed collaborative jet aircraft fly reconnaissance and radar-relay missions alongside next-generation crewed fighters.</li>
  <li><strong>75% Probability (2027–2030) — Resilient LEO Orbital Mesh Networks:</strong> Thousands of laser-linked micro-satellites replace single-point-of-failure orbital assets for secure maritime and aviation telemetry.</li>
  <li><strong>60% Probability (2029–2030) — Quantum Inertial Navigation Enters Service:</strong> Submarines and long-range aircraft deploy quantum-sensor navigation backups that remain 100% accurate even when GPS signals are jammed.</li>
</ul>"""
    },
    {
        "id": "ic_defense_aerospace_forecast_2027",
        "title": "Global Defense & Aerospace Tech Forecast 2027: Autonomous Systems, Stealth & Counter-UAV Radar",
        "category": "Defense & Aerospace",
        "date": "Dec 27, 2026",
        "description": "An analytical overview of how software-defined radar, collaborative uncrewed aircraft, and hypersonic propulsion research are modernizing global aerospace budgets.",
        "image": "images/blogs/defense-aerospace.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Global aerospace and defense procurement is undergoing its biggest technological shift in decades: moving away from slow, hardware-locked platforms toward <strong>software-defined systems, sensor fusion, and uncrewed wingman aircraft</strong>.</p>
<h2>4 Aerospace &amp; Defense Tech Trends Shaping 2027</h2>
<ul>
  <li><strong>Collaborative Combat Aircraft (CCA):</strong> Next-generation jet programs across the US, Europe, and Asia pair crewed command aircraft with lower-cost autonomous reconnaissance and electronic-support drones.</li>
  <li><strong>Layered Counter-UAV Defense:</strong> Modern airports, naval vessels, and critical infrastructure are adopting multi-sensor radar, RF detection, and directed-energy prototypes to counter small commercial drones safely.</li>
  <li><strong>Software-Defined Avionics:</strong> Just like modern cars, aerospace platforms now receive encrypted over-the-air sensor and radar software upgrades rather than waiting years for physical hardware swaps.</li>
  <li><strong>Defense Industrial Digitization:</strong> Digital twins and AI predictive maintenance are cutting aircraft turnaround times and spare-parts bottlenecks significantly.</li>
</ul>"""
    },
    {
        "id": "ic_orbital_satellites_cyber_defense_2027",
        "title": "Space & Cyber Defense Forecast: Low-Earth Orbit Constellations & Quantum-Safe Encryption",
        "category": "Defense & Aerospace",
        "date": "Dec 22, 2026",
        "description": "Why resilient LEO satellite meshes, GPS-independent navigation, and post-quantum cryptography are top priorities for national security agencies in 2027.",
        "image": "images/blogs/defense-radar.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Modern communications, banking, aviation, and maritime logistics all rely on fragile orbital infrastructure. In 2027, aerospace agencies are investing heavily in making space and cyber networks resilient against disruption.</p>
<h2>Key Orbital &amp; Cyber Priorities</h2>
<ul>
  <li><strong>Proliferated LEO Satellite Meshes:</strong> Instead of relying on a few expensive geostationary satellites, nations are deploying hundreds of smaller, laser-linked Low-Earth Orbit satellites that keep working even if individual nodes fail.</li>
  <li><strong>Post-Quantum Cryptography (PQC):</strong> Following NIST's finalized post-quantum standards, governments and enterprises are upgrading TLS and long-term archives against future quantum decryption threats.</li>
  <li><strong>GPS-Free Optical &amp; Inertial Navigation:</strong> Aircraft and maritime vessels are testing quantum magnetometers and star-tracking optical systems as jam-proof backups to satellite GPS.</li>
</ul>"""
    },

    # ── 5. VEHICLES & EVs ────────────────────────────────────────────────────
    {
        "id": "ic_predict_vehicles_2027_2030_future_cars",
        "title": "2027–2030 Vehicle Predictions: 1,000km EVs, $22k Electric Cars & Hands-Off Highways",
        "category": "Vehicles & EVs",
        "date": "Dec 27, 2026",
        "description": "Our automotive prediction scorecard for 2027–2030: when solid-state batteries hit mass production, why EV prices are dropping fast, and what happens to petrol resale values.",
        "image": "images/blogs/vehicles-ev.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Thinking about buying a new car in the next two years? The automotive market between 2027 and 2030 is about to flip three long-standing assumptions about range, charging time, and sticker price.</p>
<h2>2027–2030 Automotive Prediction Scorecard</h2>
<ul>
  <li><strong>90% Probability (2027) — Price Parity Between EVs &amp; Petrol Cars:</strong> Cheaper LFP battery packs and gigacasting factories bring mainstream compact EVs into the $22,000–$28,000 bracket across Europe, Asia, and Australia.</li>
  <li><strong>80% Probability (2027–2028) — 12-Minute Fast Charging Goes Mainstream:</strong> 800V–900V EV platforms add 350–400km of real highway range in the time it takes to grab a coffee.</li>
  <li><strong>65% Probability (2028–2029) — First Mass-Market Semi-Solid &amp; Solid-State Flagships:</strong> Premium sedans and SUVs cross the 1,000km single-charge mark while weighing 20% less than current packs.</li>
  <li><strong>70% Probability (2028–2030) — Hands-Off Level 3 Highway Pilots Expand:</strong> Certified eyes-off highway driving spreads from luxury flagships into mainstream family SUVs in the US, UK, Germany, and Japan.</li>
</ul>
<h2>Smart Buyer Tip</h2>
<p>If you buy an EV in 2027, prioritize <strong>800V charging architecture and V2L/V2H home backup support</strong> — those two features will hold resale value best heading into 2030.</p>"""
    },
    {
        "id": "ic_vehicles_ev_forecast_2027",
        "title": "Vehicles & EV Forecast 2027: Solid-State Batteries, 800V Fast Charging & Software-Defined Cars",
        "category": "Vehicles & EVs",
        "date": "Dec 27, 2026",
        "description": "What car buyers can expect over the next 36 months: 10-minute ultra-fast charging, semi-solid-state battery packs, and affordable $25k–$30k global EVs.",
        "image": "images/blogs/vehicles-ev.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>The automotive industry is moving past early-adopter EVs into a fierce wave of practical, affordable, fast-charging vehicles. Between 2027 and 2029, battery chemistry and in-car software will matter just as much as horsepower.</p>
<h2>What's Coming to Showrooms in 2027–2029</h2>
<ul>
  <li><strong>800V Architecture Trickling Down:</strong> Once reserved for $100,000 flagship EVs, 800-volt platforms are reaching mid-range SUVs and sedans — delivering 10% to 80% fast charges in roughly 15–18 minutes.</li>
  <li><strong>Semi-Solid &amp; LFP Battery Breakthroughs:</strong> Lithium Iron Phosphate (LFP) packs now offer 500km+ range with lower fire risk and longer cycle life, while early semi-solid-state flagship packs push past 900km.</li>
  <li><strong>Hybrid Renaissance:</strong> Plug-in hybrids (PHEVs) with 100km+ pure electric range remain a massive bridge choice in regions where public fast-charging networks are still expanding.</li>
  <li><strong>Software-Defined Vehicles (SDVs):</strong> Automakers are consolidating dozens of legacy ECUs into centralized high-compute chips for smoother infotainment, driver-assist safety, and OTA updates.</li>
</ul>"""
    },
    {
        "id": "ic_ev_battery_autonomous_forecast_2027",
        "title": "Autonomous Driving & Charging Infrastructure Forecast: Where Level 3 & Robotaxis Stand",
        "category": "Vehicles & EVs",
        "date": "Dec 21, 2026",
        "description": "Hands-off highway driving, NACS universal charging adoption, and battery recycling economics — a realistic buyer's guide to the next wave of mobility.",
        "image": "images/blogs/vehicles-battery.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Autonomous driving hype has finally met real-world engineering discipline. Instead of promising fully driverless cars everywhere overnight, automakers are shipping reliable <strong>Level 2+ and Level 3 highway assist</strong> systems that dramatically cut driver fatigue.</p>
<h2>3 Practical Mobility Shifts for Everyday Drivers</h2>
<ul>
  <li><strong>Standardized Fast-Charging Plugs:</strong> Unified charging standards (NACS in North America, CCS2 in Europe/UK/Australia) are ending adapter headaches and making road trips seamless.</li>
  <li><strong>Vehicle-to-Home (V2H) Backup Power:</strong> More new EVs double as giant home batteries, powering household essentials during grid outages or peak electricity tariffs.</li>
  <li><strong>Second-Life Battery Recycling:</strong> Retired EV batteries are increasingly repurposed into solar-farm grid storage before raw lithium and nickel are recycled back into new cells.</li>
</ul>"""
    },

    # ── 6. CLIMATE & HAZARDS ──────────────────────────────────────────────────
    {
        "id": "ic_predict_weather_monsoon_climate_2027_2030",
        "title": "2027–2030 Global Weather & Monsoon Forecast: AI Storm Models, El Niño & Flood Risks",
        "category": "Climate & Hazards",
        "date": "Dec 27, 2026",
        "description": "How AI weather models are transforming 15-day cyclone and monsoon forecasting across the Indian Ocean, South Asia, UK & US — plus our 2027–2030 climate risk outlook.",
        "image": "images/blogs/climate-weather.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Weather forecasting is experiencing its biggest accuracy leap in 50 years. Graph-based AI weather models now predict tropical cyclone tracks and extreme rainfall bursts up to 10–15 days ahead — giving coastal cities and farmers crucial extra days to prepare.</p>
<h2>2027–2030 Weather &amp; Climate Outlook Scorecard</h2>
<ul>
  <li><strong>85% Probability (2027–2028) — More Intense Short-Burst Monsoons:</strong> Warmer Indian Ocean and Pacific sea-surface temperatures carry more atmospheric moisture, turning normal monsoon weeks into sudden high-intensity cloudbursts across South Asia and Sri Lanka.</li>
  <li><strong>80% Probability (2027–2030) — AI 15-Day Hyper-Local Storm Alerts:</strong> National meteorological departments pair traditional physics supercomputers with AI models to issue neighborhood-level flood and wind advisories directly to smartphones.</li>
  <li><strong>75% Probability (2027–2029) — Sharper Heatwave Spikes in Europe, UK &amp; North America:</strong> Urban cooling plans, grid battery storage, and heat-resilient construction become top municipal priorities.</li>
  <li><strong>65% Likely (2027–2030) — Indian Ocean Dipole &amp; ENSO Swings:</strong> Faster swings between dry spells and heavy-rain phases require smarter reservoir management and flood drainage upgrades.</li>
</ul>
<h2>Practical Preparedness Tip</h2>
<p>Always verify severe storm advisories with official meteorological departments (such as the Department of Meteorology, Met Office, NOAA, or BOM) and keep offline emergency contacts and solar power banks ready during monsoon peaks.</p>"""
    },
    {
        "id": "ic_predict_earthquake_tsunami_landslide_2027_2030",
        "title": "Earthquake, Tsunami & Landslide Risk Forecast (2027–2030): AI Early-Warning Tech & Safety",
        "category": "Climate & Hazards",
        "date": "Dec 26, 2026",
        "description": "What science can and cannot predict about earthquakes, Indian Ocean & Pacific tsunamis, and hill-country landslides — plus the AI early-warning tech saving lives by 2030.",
        "image": "images/blogs/seismic-hazards.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>No scientist or AI on Earth can predict the exact calendar date of an earthquake — anyone claiming otherwise is spreading misinformation. What modern geophysics and AI <strong>can</strong> do in 2027–2030 is detect seismic P-waves, deep-ocean tsunami pressure shifts, and unstable hill-country slopes fast enough to save thousands of lives.</p>
<h2>2027–2030 Seismic, Tsunami &amp; Landslide Tech Scorecard</h2>
<ul>
  <li><strong>90% Probability (2027–2028) — Smartphone Seismic Early-Warning Networks Expand:</strong> Billions of Android and iOS accelerometers act as a global seismic mesh, sending 10–45 second shaking alerts before destructive S-waves arrive.</li>
  <li><strong>85% Probability (2027–2029) — Satellite InSAR Landslide &amp; Earth-Slip Monitoring:</strong> Radar satellites detect millimeter-scale hillside movement after heavy monsoon rains — flagging high-risk earth-slip zones in mountainous regions like Sri Lanka's central highlands, the Himalayas, and Japan days before slopes fail.</li>
  <li><strong>80% Probability (2027–2030) — Next-Gen Subsea Fiber &amp; DART Tsunami Sensors:</strong> Telecom subsea cables equipped with acoustic-pressure sensors across the Indian Ocean and Pacific Ring of Fire slash tsunami confirmation times to under 3 minutes.</li>
  <li><strong>70% Probability (2028–2030) — Automated Utility &amp; Rail Shutoffs:</strong> High-speed trains, gas pipelines, and power substations increasingly trigger automatic safe-shutdowns the instant regional seismic arrays detect major P-wave activity.</li>
</ul>
<h2>3 Essential Natural Hazard Readiness Rules</h2>
<p>1) <strong>Landslides / Earth Slips:</strong> Watch for sudden muddy stream water, leaning trees, or fresh wall cracks during multi-day heavy rain — evacuate early on official NBRO/geological advisories. 2) <strong>Earthquakes:</strong> Drop, Cover, and Hold On — never run outside while glass and masonry are falling. 3) <strong>Tsunamis:</strong> If you feel strong coastal shaking or see the sea recede unusually fast, move immediately to high ground without waiting for a siren.</p>"""
    },

    # ── 7. FINANCE & TOOLS ───────────────────────────────────────────────────
    {
        "id": "ic_uk_vat_guide_2026",
        "title": "UK VAT Explained (2026): Adding & Removing 20% VAT Without Invoice Mistakes",
        "category": "Economy & Markets",
        "date": "Dec 27, 2026",
        "description": "A practical guide for UK freelancers and small businesses on calculating 20% VAT, extracting VAT from gross prices, and avoiding common HMRC invoice errors.",
        "image": "images/blogs/finance-tools.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>One of the most common mistakes on UK client invoices is subtracting 20% from a VAT-inclusive figure instead of dividing by <code>1.20</code> — a tiny slip that silently eats into your profit margin.</p>
<h2>The Two Essential UK VAT Formulas</h2>
<ul>
  <li><strong>Add 20% VAT (Net → Gross):</strong> Multiply by <code>1.20</code> (£500 × 1.20 = <strong>£600</strong>).</li>
  <li><strong>Remove 20% VAT (Gross → Net):</strong> Divide by <code>1.20</code> (£600 ÷ 1.20 = <strong>£500</strong>, not £480!).</li>
</ul>
<p>Check any net or gross amount in 2 seconds with our free <a href="tools/uk-vat-calculator.html" style="color:#04AA6D;font-weight:700;">UK VAT Calculator</a> or create an HMRC-ready PDF with our <a href="tools/uk-invoice-generator.html" style="color:#04AA6D;font-weight:700;">Free UK Invoice Generator</a>.</p>"""
    },
    {
        "id": "ic_uk_stamp_duty_mortgage_2026",
        "title": "UK Stamp Duty (SDLT) & Monthly Mortgage Maths: What Buyers Need to Budget",
        "category": "Economy & Markets",
        "date": "Dec 24, 2026",
        "description": "Buying a home in England or Northern Ireland? Learn how Stamp Duty Land Tax slices work, how deposit size shifts monthly repayments, and how to stress-test rates.",
        "image": "images/blogs/finance-property.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>Stamp Duty Land Tax (SDLT) works like income tax: you only pay each percentage on the slice of the property price inside that band, not on the entire purchase price.</p>
<h2>Smart Mortgage Stress-Testing</h2>
<p>Before booking viewings, test your monthly budget at +1% above today's fixed rate so you stay comfortable when your initial deal ends. Run your exact breakdown with our <a href="tools/uk-mortgage-stamp-duty-calculator.html" style="color:#04AA6D;font-weight:700;">Free UK Mortgage &amp; Stamp Duty Calculator</a> or estimate net income with our <a href="tools/uk-salary-calculator.html" style="color:#04AA6D;font-weight:700;">UK Salary Calculator</a>.</p>"""
    },
    {
        "id": "ic_global_tax_us_au_ca_2026",
        "title": "US Sales Tax, Australia 10% GST & Canada HST: Quick Cross-Border Guide (2026)",
        "category": "Economy & Markets",
        "date": "Dec 20, 2026",
        "description": "Invoicing international clients? Compare US state sales taxes, Australia's 1/11th GST rule, and Canada's GST/HST/PST province rates in one handy reference.",
        "image": "images/blogs/finance-global.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>If you sell digital products or freelance globally, tax rules change the moment you cross borders:</p>
<ul>
  <li><strong>USA:</strong> Combined state + local sales tax ranges from 0% (Oregon, Delaware, Montana, New Hampshire) to 10%+ in parts of California and Washington. Use our <a href="tools/us-sales-tax-mortgage-calculator.html" style="color:#04AA6D;font-weight:700;">US Sales Tax &amp; Mortgage Calculator</a>.</li>
  <li><strong>Australia:</strong> Flat 10% GST — divide any GST-inclusive price by <code>11</code> to find the exact GST portion. Use our <a href="tools/australia-gst-tax-calculator.html" style="color:#04AA6D;font-weight:700;">Australia GST &amp; Tax Calculator</a>.</li>
  <li><strong>Canada:</strong> 5% GST in Alberta, 13% HST in Ontario, 14.975% GST+QST in Quebec. Use our <a href="tools/canada-gst-hst-calculator.html" style="color:#04AA6D;font-weight:700;">Canada GST/HST Calculator</a>.</li>
</ul>"""
    },

    # ── 7. WEB DESIGN ────────────────────────────────────────────────────────
    {
        "id": "ic_website_cost_2026_guide",
        "title": "How Much Does a Professional Business Website Cost in 2026? (Honest Breakdown)",
        "category": "Web Design",
        "date": "Dec 21, 2026",
        "description": "From fast landing pages to full e-commerce stores — what actually drives website pricing, what never to overpay for, and how to measure real ROI.",
        "image": "images/blogs/web-design.webp",
        "source": "Infinite Creative Editorial",
        "body_html": """<p>A business website isn't priced by page count — it's priced by the revenue job it performs. Mobile speed under 2 seconds, clear above-the-fold lead capture, and technical SEO schema from day one separate client-winning websites from digital brochures.</p>
<p>Explore transparent one-time pricing on our <a href="packages.html" style="color:#04AA6D;font-weight:700;">Packages Page</a> or view live client results in our <a href="portfolio.html" style="color:#04AA6D;font-weight:700;">Portfolio</a>.</p>"""
    },
]


def discover_flash_models(api_key):
    """Auto-discover active Gemini Flash models for this key via ListModels so model retirements never break the bot."""
    defaults = ["gemini-flash-latest", "gemini-3-flash-preview", "gemini-3.0-flash", "gemini-2.5-flash"]
    try:
        req = urllib.request.Request(
            "https://generativelanguage.googleapis.com/v1beta/models?pageSize=50",
            headers={"x-goog-api-key": api_key},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        discovered = []
        for m in data.get("models", []):
            name = m.get("name", "").replace("models/", "")
            methods = m.get("supportedGenerationMethods", [])
            if "generateContent" in methods and "gemini" in name and "flash" in name and "tts" not in name and "image" not in name and "audio" not in name:
                discovered.append(name)
        # Prefer newest version (e.g., gemini-3 / gemini-flash-latest) first
        discovered.sort(key=lambda s: ("latest" not in s, s), reverse=True)
        seen = set()
        result = []
        for m in discovered + defaults:
            if m not in seen:
                seen.add(m)
                result.append(m)
        return result[:6]
    except Exception:
        return defaults


def _fetch_rss_headlines(url, limit=6):
    """Fetch fresh headline titles + pubDate from an RSS feed (research signals only — zero article copying)."""
    items = []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 InfiniteIntelligenceBot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            xml_bytes = resp.read()
        root = ET.fromstring(xml_bytes)
        for item in root.findall(".//item")[:limit]:
            title = (item.findtext("title") or "").strip()
            pub = (item.findtext("pubDate") or "").strip()[:22]
            if title:
                items.append(f"- [{pub}] {title}" if pub else f"- {title}")
    except Exception as exc:
        print(f"DEBUG: RSS signal skip ({url[:45]}): {exc}")
    return items


def _fetch_usgs_quakes(limit=5):
    """Fetch live M4.5+ global earthquakes from official USGS GeoJSON feed (last 7 days)."""
    items = []
    try:
        url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 InfiniteIntelligenceBot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        feats = sorted(
            data.get("features", []),
            key=lambda f: float((f.get("properties") or {}).get("mag") or 0),
            reverse=True,
        )[:limit]
        for f in feats:
            p = f.get("properties") or {}
            mag = p.get("mag")
            place = p.get("place")
            tsunami = " [TSUNAMI ALERT]" if p.get("tsunami") else ""
            if place:
                items.append(f"- [USGS M{mag}] {place}{tsunami}")
    except Exception as exc:
        print(f"DEBUG: USGS signal skip: {exc}")
    return items


def fetch_live_signals(target_cat):
    """
    Gather live real-world research signals (last 48h–7d) for the target category.
    Purely headlines & official USGS/GDACS alert summaries so Gemini forecasts based on
    ACTUAL current global events + historical patterns (zero copying).
    """
    gnews = lambda q: f"https://news.google.com/rss/search?q={urllib.parse.quote(q)}&hl=en-US&gl=US&ceid=US:en"
    signals = []

    if target_cat == "World Politics":
        signals += _fetch_rss_headlines("https://feeds.bbci.co.uk/news/world/rss.xml", 6)
        signals += _fetch_rss_headlines(gnews("geopolitics diplomacy summit sanctions world news when:2d"), 6)
    elif target_cat == "Defense & Aerospace":
        signals += _fetch_rss_headlines(gnews("defense aerospace military aviation satellite launch when:3d"), 6)
        signals += _fetch_rss_headlines("https://feeds.bbci.co.uk/news/world/rss.xml", 4)
    elif target_cat == "Climate & Hazards":
        signals += _fetch_usgs_quakes(5)
        signals += _fetch_rss_headlines("https://www.gdacs.org/xml/rss.xml", 5)
        signals += _fetch_rss_headlines(gnews("extreme weather cyclone flood monsoon climate news when:3d"), 4)
    elif target_cat == "AI & Tech":
        signals += _fetch_rss_headlines("https://techcrunch.com/feed/", 6)
        signals += _fetch_rss_headlines("https://feeds.arstechnica.com/arstechnica/index", 6)
    elif target_cat == "Science & Space":
        signals += _fetch_rss_headlines("https://www.nasa.gov/news-release/feed/", 6)
        signals += _fetch_rss_headlines(gnews("space mission rocket launch astronomy science breakthrough when:3d"), 6)
    elif target_cat == "Economy & Markets":
        signals += _fetch_rss_headlines("https://feeds.bbci.co.uk/news/business/rss.xml", 6)
        signals += _fetch_rss_headlines(gnews("stock market gold price currency exchange rate inflation Fed when:2d"), 6)
    elif target_cat == "Crypto & Markets":
        signals += _fetch_rss_headlines(gnews("Bitcoin Ethereum crypto market ETF regulation news when:2d"), 10)
    elif target_cat == "Cybersecurity":
        signals += _fetch_rss_headlines(gnews("cybersecurity zero-day CVE ransomware CISA security patch when:3d"), 10)
    elif target_cat == "Sport":
        signals += _fetch_rss_headlines("https://feeds.bbci.co.uk/sport/rss.xml", 10)
    elif target_cat == "Vehicles & EVs":
        signals += _fetch_rss_headlines(gnews("electric vehicle EV battery automotive launch news when:3d"), 10)
    elif target_cat == "Entertainment & Gaming":
        signals += _fetch_rss_headlines("https://variety.com/feed/", 6)
        signals += _fetch_rss_headlines("https://feeds.ign.com/ign/all", 6)
    elif target_cat == "Sri Lanka & World":
        signals += _fetch_rss_headlines("https://economynext.com/feed/", 5)
        signals += _fetch_rss_headlines("https://www.adaderana.lk/rss.php", 5)
        signals += _fetch_rss_headlines(gnews('"Sri Lanka" (India OR China OR US OR IMF OR trade) when:4d'), 4)
    elif target_cat == "Global Threats & Hazards":
        signals += _fetch_usgs_quakes(5)
        signals += _fetch_rss_headlines("https://www.gdacs.org/xml/rss.xml", 5)
        signals += _fetch_rss_headlines(gnews("solar storm tsunami cyclone emergency alert NOAA when:3d"), 4)
    else:
        signals += _fetch_rss_headlines(gnews("web development Google SEO Core Web Vitals CSS when:7d"), 6)

    # Deduplicate while preserving order
    seen = set()
    clean = []
    for s in signals:
        if s not in seen:
            seen.add(s)
            clean.append(s)
    return "\n".join(clean[:12])


def _extract_json_object(text):
    """Robustly extract a JSON object even if grounded response includes surrounding text or fences."""
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except Exception:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            return json.loads(text[start : end + 1])
        raise


def call_gemini(api_key, prompt):
    """
    Call Gemini cleanly — auto-discovers active Flash models, tries live Google Search
    grounding first so forecasts reflect TODAY's real world events, and falls back to
    strict JSON mode seamlessly.
    """
    api_key = api_key.strip().strip('"').strip("'")
    models = discover_flash_models(api_key)

    # Payload 1: Live Google Search Grounding enabled (verifies real breaking news!)
    grounded_payload = json.dumps({
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "tools": [{"google_search": {}}],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 8192,
        },
    }).encode("utf-8")

    # Payload 2: Strict JSON fallback (still fed our live RSS + USGS + GDACS signals!)
    strict_payload = json.dumps({
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.75,
            "maxOutputTokens": 8192,
            "responseMimeType": "application/json",
        },
    }).encode("utf-8")

    errors = []
    for m in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
        headers = {"Content-Type": "application/json", "x-goog-api-key": api_key}
        for mode_name, payload_bytes in (("grounded", grounded_payload), ("json", strict_payload)):
            tag = f"{m}/{mode_name}"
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
                parsed = _extract_json_object(text)
                print(f"SUCCESS: Gemini generated article via {tag}")
                return parsed
            except urllib.error.HTTPError as exc:
                err_body = ""
                try:
                    err_body = exc.read().decode("utf-8", errors="replace").replace("\n", " ")[:140]
                except Exception:
                    pass
                msg = f"{tag} -> HTTP {exc.code}: {err_body}"
                print("DEBUG:", msg)
                errors.append(msg)
                if exc.code == 404:
                    break  # Model not available; skip to next model
            except Exception as exc:
                msg = f"{tag} -> {str(exc)[:120]}"
                print("DEBUG:", msg)
                errors.append(msg)
    raise RuntimeError(" | ".join(errors))


STATUS_FILE = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../data/bot-status.json")
)


def write_status(status, message, key_configured=False):
    try:
        with open(STATUS_FILE, "w", encoding="utf-8") as sf:
            json.dump({
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "key_configured": key_configured,
                "status": status,
                "message": str(message)[:400],
            }, sf, indent=2)
    except Exception:
        pass


def generate_unique_cover(api_key, image_prompt, slug, fallback_image):
    """
    Generate a crisp, watermark-free 800x450 WebP editorial cover via Google's
    native Gemini/Imagen API using GEMINI_API_KEY. Never uses watermarked third-party
    generators; falls back cleanly to our ultra-sharp topic-matched WebP covers.
    """
    if not image_prompt or not api_key:
        return fallback_image
    try:
        import base64
        from PIL import Image
    except Exception:
        return fallback_image

    clean_prompt = (
        f"Ultra-sharp editorial magazine cover photograph, 16:9 widescreen, dark cinematic "
        f"obsidian and emerald lighting, NO text, NO words, NO logos, NO watermarks: {image_prompt.strip()}"
    )

    # Try Google Imagen 3 / Gemini native image generation (100% watermark-free)
    imagen_models = ["imagen-3.0-generate-002", "imagen-4.0-fast-generate-001"]
    for m in imagen_models:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:predict"
            payload = json.dumps({
                "instances": [{"prompt": clean_prompt}],
                "parameters": {"sampleCount": 1, "aspectRatio": "16:9"}
            }).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=payload,
                headers={"Content-Type": "application/json", "x-goog-api-key": api_key.strip()},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            b64 = data["predictions"][0]["bytesBase64Encoded"]
            raw = base64.b64decode(b64)
            im = Image.open(BytesIO(raw)).convert("RGB").resize((800, 450), Image.Resampling.LANCZOS)
            rel_path = f"images/blogs/ai_{slug}.webp"
            abs_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../", rel_path))
            os.makedirs(os.path.dirname(abs_path), exist_ok=True)
            im.save(abs_path, "WEBP", quality=84, method=6)
            print(f"GENERATED CRISP COVER ({m}): {rel_path} ({os.path.getsize(abs_path)//1024} KB)")
            return rel_path
        except Exception as exc:
            print(f"DEBUG: Image model {m} skipped: {str(exc)[:100]}")

    return fallback_image


WORLD_NEWS_ROTATION = [
    "World Politics",
    "Economy & Markets",
    "AI & Tech",
    "Climate & Hazards",
    "Science & Space",
    "Defense & Aerospace",
    "Crypto & Markets",
    "Cybersecurity",
    "Sport",
    "Vehicles & EVs",
    "Entertainment & Gaming",
    "Sri Lanka & World",
    "Global Threats & Hazards",
]

LEGACY_CATEGORY_MAP = {
    "AI Forecast": "AI & Tech",
    "Tech Forecast": "Science & Space",
    "Finance & Tools": "Economy & Markets",
}


def generate_gemini_article(articles):
    """Generate 1 fresh, live-signal World News briefing rotating strictly across the 11 World News sections."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("INFO: GEMINI_API_KEY not set — keeping curated original editorial library.")
        write_status("skipped", "GEMINI_API_KEY secret is empty or not set", False)
        return None

    # Strict round-robin rotation across the World News sections
    counts = {c: 0 for c in CATEGORIES}
    img_usage = {}
    for a in articles:
        if a.get("category") in counts:
            counts[a["category"]] += 1
        if a.get("image"):
            img_usage[a["image"]] = img_usage.get(a["image"], 0) + 1

    last_cat = articles[0].get("category") if articles else None
    if last_cat in WORLD_NEWS_ROTATION:
        next_idx = (WORLD_NEWS_ROTATION.index(last_cat) + 1) % len(WORLD_NEWS_ROTATION)
        target_cat = WORLD_NEWS_ROTATION[next_idx]
    else:
        target_cat = WORLD_NEWS_ROTATION[0]

    existing_titles = "\n".join(f"- {a['title']}" for a in articles[:25])
    now_dt = datetime.now(timezone.utc)
    today_str = now_dt.strftime("%b %d, %Y").replace(" 0", " ")

    safety_note = ""
    if target_cat in ("World Politics", "Defense & Aerospace"):
        safety_note = (
            "- Maintain a strictly objective, neutral, non-partisan, non-graphic, "
            "Google AdSense-compliant newsroom tone (zero sensationalism or graphic violence)."
        )
    elif target_cat in ("Climate & Hazards", "Global Threats & Hazards"):
        safety_note = (
            "- Maintain a strictly scientific, calm, non-alarmist, Google AdSense-compliant tone. "
            "Cite only verified USGS/GDACS/NOAA/weather observations — never fabricate exact future earthquake/tsunami dates."
        )
    elif target_cat == "Sri Lanka & World":
        safety_note = (
            "- Maintain a strictly objective, balanced, non-partisan newsroom tone covering Sri Lanka's public bilateral, "
            "trade, port, energy, IMF, and diplomatic developments — never speculate about hidden agendas or unverified rumors."
        )
    elif target_cat in ("Economy & Markets", "Crypto & Markets"):
        safety_note = (
            "- Maintain an objective financial-news tone (BBC Business / Reuters style). "
            "Add a brief note that the article is informational news analysis and NOT financial or investment advice."
        )

    live_signals = fetch_live_signals(target_cat)
    signals_block = (
        f"\nLIVE REAL-WORLD NEWS SIGNALS FROM THE LAST 48–72 HOURS (synthesize completely original news reporting & analysis — NEVER copy headlines or text verbatim!):\n{live_signals}\n"
        if live_signals
        else ""
    )

    prompt = f"""You are a senior World News editor & analyst for Infinite Creative (https://infiniteweb.dev).
Today's date is {today_str}.
Write ONE crisp, timely, 100% original **World News Briefing & Explainer** (**850–1,200 words**) specifically for the news section: **{target_cat}**.

IMPORTANT: Verifiable Yes/No probability predictions and forecasts live on our separate dedicated AI Predictions page (predictions.html).
So do NOT include a "Prediction Scorecard" or percentage probability guesses in this article! Focus purely on **real breaking news, verified facts, background context, global impact, and key developments to watch**.
{signals_block}

Do NOT repeat any existing title:
{existing_titles}

Required Newsroom Structure (clear, trustworthy, AdSense-safe):
1. Opening lead (<p>...</p>): 2–3 sharp sentences summarizing the most important breaking development(s) in {target_cat} right now ({today_str}).
2. Key Facts Box: <div style="background:#f0fdf4;border-left:4px solid #04AA6D;border-radius:10px;padding:16px 20px;margin:20px 0;"> with 3–4 punchy factual bullet takeaways.
3. <h2>What Happened &amp; Latest Developments</h2>: 2–3 well-structured paragraphs synthesizing today's real news cleanly in original prose.
4. <h2>Context &amp; Snapshot Table</h2>: A clean HTML <table> (wrapped in <div style="overflow-x:auto;">) summarizing the key actors/metrics/events, status, and global significance.
5. <h2>Global &amp; Regional Impact</h2>: How this story affects readers, industries, or economies across the UK, USA, Europe, Australia, and South Asia.
6. <h2>What to Watch Next</h2>: 3 concrete upcoming milestones, official announcements, or dates journalists are tracking (factual — no invented probability percentages!).
7. <h2>Frequently Asked Questions</h2>: 3 concise reader Q&amp;As (<h3>Question</h3><p>Answer</p>).

Strict rules:
- Write like a sharp human newsroom journalist (Reuters / BBC / Economist tone): neutral, accurate, crisp, zero AI clichés ("In today's fast-paced world", "delve into", "tapestry").
{safety_note}
- Use clean semantic HTML in body_html (<p>, <h2>, <h3>, <ul>, <ol>, <li>, <table>, <thead>, <tbody>, <tr>, <th>, <td>, <div>, <strong>, <code>). No <html> or <body> wrapper tags.
- Include 1 natural internal link to either predictions.html (for readers who want data-backed Yes/No forecasts), tools/index.html, or services.html where relevant.
- Return ONLY valid JSON with exact keys:
  "title" (string, timely news headline under 80 chars),
  "description" (string, 120-165 chars),
  "image_prompt" (string, 15-25 words describing a vivid, specific, text-free 16:9 newsroom magazine cover scene for THIS exact story),
  "body_html" (string, clean HTML, at least 800 words)
"""

    try:
        article_data = call_gemini(api_key, prompt)
        title = article_data.get("title", "").strip()
        body_html = article_data.get("body_html", "").strip()
        desc = article_data.get("description", "").strip()
        img_prompt = article_data.get("image_prompt", "").strip()

        if not title or len(body_html) < 400:
            print("WARN: Generated article too short; skipping.")
            return None

        slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")[:38]
        img_pool = CATEGORY_IMAGES.get(target_cat, ["images/blogs/world-politics.webp"])
        # Pick the least-used cover image in the pool to avoid adjacent duplicate thumbnails
        fallback_img = min(img_pool, key=lambda p: img_usage.get(p, 0))
        img = generate_unique_cover(api_key, img_prompt, f"{slug}_{now_dt.strftime('%Y%m%d')}", fallback_img)

        write_status("published", f"[{target_cat}] {title}", True)
        return {
            "id": f"ic_news_{slug}_{datetime.now(timezone.utc).strftime('%Y%m%d')}",
            "title": title,
            "category": target_cat,
            "date": today_str,
            "description": desc,
            "image": img,
            "body_html": body_html,
            "source": "Infinite World News",
            "fetched_at": datetime.now(timezone.utc).isoformat(),
        }
    except Exception as exc:
        print(f"WARN: Gemini generation skipped ({exc})")
        write_status("error", str(exc).replace(api_key, "***"), True)
        return None


def main():
    now_iso = datetime.now(timezone.utc).isoformat()

    existing_by_id = {}
    if os.path.exists(OUTPUT_FILE):
        try:
            with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
                old = json.load(f)
            for art in old.get("articles", []):
                cat = LEGACY_CATEGORY_MAP.get(art.get("category"), art.get("category"))
                if str(art.get("id", "")).startswith("ic_") and cat in CATEGORY_IMAGES:
                    art["category"] = cat
                    existing_by_id[art["id"]] = art
        except Exception:
            existing_by_id = {}

    by_id = dict(existing_by_id)
    for art in CURATED_ORIGINAL_ARTICLES:
        # Only insert if missing or if existing copy is shorter than curated copy
        if art["id"] not in by_id or len(by_id[art["id"]].get("body_html", "")) < len(art["body_html"]):
            entry = dict(art)
            entry["fetched_at"] = now_iso
            by_id[art["id"]] = entry

    articles = list(by_id.values())

    new_art = generate_gemini_article(articles)
    if new_art and new_art["id"] not in by_id:
        articles.insert(0, new_art)
        print(f"PUBLISHED NEW WORLD NEWS ARTICLE [{new_art['category']}]: {new_art['title']}")
    elif os.path.exists(OUTPUT_FILE) and len(by_id) == len(existing_by_id):
        print("INFO: No new article generated; leaving data/blogs.json unchanged.")
        return

    articles = articles[:MAX_ARTICLES]

    payload = {
        "updated_at": now_iso,
        "count": len(articles),
        "articles": articles,
    }

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print(f"SUCCESS: Saved {len(articles)} original articles across {len(CATEGORIES)} World News sections!")


if __name__ == "__main__":
    main()
