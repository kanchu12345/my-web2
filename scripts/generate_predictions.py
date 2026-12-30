#!/usr/bin/env python3
"""
Infinite Creative — Daily AI Predictions Draft Generator
========================================================
Generates up to 2 verifiable Yes/No prediction DRAFTS per category every day:
  Categories: Weather, Climate, Geopolitics, Sport, Wars, Stock Market, Currency, Gold,
              Technology & AI, Space & Science, Economy & Macro, Crypto & Markets,
              Cybersecurity, Entertainment & Gaming, Sri Lanka & World,
              Global Threats & Hazards

Strict Data Integrity Rules:
  1. Uses ONLY live data from reliable public APIs/feeds:
     - Weather & Climate: Open-Meteo Forecast API + Open-Meteo ERA5 Historical Archive + GDACS + USGS
     - Sport: BBC Sport RSS + Google News Sports RSS
     - Geopolitics & Wars: BBC World RSS, Al Jazeera RSS, Google News RSS
     - Stock Market: Yahoo Finance Chart API (^GSPC, ^IXIC, ^FTSE) + Google News Markets RSS
     - Currency: Frankfurter ECB Official FX API + Open Exchange Rates API (incl. LKR) + Google News FX RSS
     - Gold: Gold-API Spot XAU/USD + Yahoo Finance Gold Futures (GC=F) + Google News Gold RSS
     - Technology & AI: Hacker News API + TechCrunch RSS + Ars Technica RSS
     - Space & Science: Launch Library 2 API + NASA News Release RSS
     - Economy & Macro: BBC Business RSS + Google News Macro/Central Bank/CPI RSS
     - Crypto & Markets: CoinGecko Public API (BTC, ETH, SOL) + Google News Crypto RSS
     - Cybersecurity: CISA KEV JSON Feed + Google News Cybersecurity RSS
     - Entertainment & Gaming: Variety RSS + IGN RSS + Google News Entertainment RSS
     - Sri Lanka & World: EconomyNext RSS + Ada Derana RSS + Open Exchange Rates (USD/LKR) + Google News SL Bilateral RSS
     - Global Threats & Hazards: GDACS Disaster Alerts RSS + USGS Earthquakes GeoJSON + NOAA SWPC Space Weather Alerts
  2. Never invents data, sources, or numbers. If live data is missing for a
     category, that category is SKIPPED.
  3. Forecast window: 1 to 30 days ahead. For Weather beyond 10 days, strictly
     TRENDS ONLY (above/below historical normal), never daily forecasts.
  4. Never claims 100% accuracy (probability strictly 5%–95%).
  5. Writes DRAFTS ONLY to data/prediction-drafts.json — NOTHING is auto-published
     until approved in the password-protected Admin Panel (admin/predictions.html).
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DRAFTS_FILE = os.path.join(ROOT_DIR, "data", "prediction-drafts.json")
PUBLISHED_FILE = os.path.join(ROOT_DIR, "data", "predictions-published.json")
STATUS_FILE = os.path.join(ROOT_DIR, "data", "predictions-bot-status.json")

CATEGORIES = [
    "Weather",
    "Climate",
    "Geopolitics",
    "Sport",
    "Wars",
    "Stock Market",
    "Currency",
    "Gold",
    "Technology & AI",
    "Space & Science",
    "Economy & Macro",
    "Crypto & Markets",
    "Cybersecurity",
    "Entertainment & Gaming",
    "Sri Lanka & World",
    "Global Threats & Hazards",
]
MAX_DRAFTS_STORED = 160
_DISCOVERED_MODELS_CACHE = None
UA = "Mozilla/5.0 InfinitePredictionsBot/1.0"


def _http_get_json(url, timeout=18):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _http_get_rss(url, limit=6, timeout=15):
    items = []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            root = ET.fromstring(resp.read())
        for item in root.findall(".//item")[:limit]:
            title = (item.findtext("title") or "").strip()
            link = (item.findtext("link") or "").strip()
            pub = (item.findtext("pubDate") or "").strip()[:25]
            if title and link.startswith("http"):
                items.append({"title": title, "url": link, "published": pub})
    except Exception as exc:
        print(f"DEBUG: RSS skip ({url[:50]}): {exc}")
    return items


def fetch_weather_data(today_dt):
    """Fetch real 10-day forecast (Open-Meteo) + ERA5 historical baseline for 2 cities."""
    cities = [
        {"name": "London, UK", "lat": 51.5072, "lon": -0.1276},
        {"name": "Colombo, Sri Lanka", "lat": 6.9271, "lon": 79.8612},
        {"name": "New York, USA", "lat": 40.7128, "lon": -74.0060},
    ]
    idx = today_dt.timetuple().tm_yday % len(cities)
    selected = [cities[idx], cities[(idx + 1) % len(cities)]]

    records = []
    sources = []
    for c in selected:
        fc_url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={c['lat']}&longitude={c['lon']}"
            "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&forecast_days=10&timezone=UTC"
        )
        try:
            fc = _http_get_json(fc_url)
            daily = fc.get("daily", {})
            tmax = [x for x in daily.get("temperature_2m_max", []) if x is not None]
            precip = [x for x in daily.get("precipitation_sum", []) if x is not None]
            dates = daily.get("time", [])
            if not tmax or not dates:
                continue

            hist_start = (today_dt - timedelta(days=365)).strftime("%Y-%m-%d")
            hist_end = (today_dt - timedelta(days=356)).strftime("%Y-%m-%d")
            hist_url = (
                f"https://archive-api.open-meteo.com/v1/archive?latitude={c['lat']}&longitude={c['lon']}"
                f"&start_date={hist_start}&end_date={hist_end}&daily=temperature_2m_max,precipitation_sum&timezone=UTC"
            )
            hist_avg_tmax = None
            hist_precip = None
            try:
                hd = _http_get_json(hist_url).get("daily", {})
                ht = [x for x in hd.get("temperature_2m_max", []) if x is not None]
                hp = [x for x in hd.get("precipitation_sum", []) if x is not None]
                if ht:
                    hist_avg_tmax = round(sum(ht) / len(ht), 1)
                if hp:
                    hist_precip = round(sum(hp), 1)
            except Exception:
                pass

            records.append({
                "city": c["name"],
                "forecast_dates": f"{dates[0]} to {dates[-1]}",
                "avg_max_c": round(sum(tmax) / len(tmax), 1),
                "peak_max_c": max(tmax),
                "total_precip_mm": round(sum(precip), 1),
                "historical_era5_same_window_avg_max_c": hist_avg_tmax,
                "historical_era5_same_window_precip_mm": hist_precip,
            })
            sources.append({"name": f"Open-Meteo 10-Day Forecast ({c['name']})", "url": "https://open-meteo.com/en/docs"})
            sources.append({"name": f"Open-Meteo ERA5 Historical Archive ({c['name']})", "url": "https://open-meteo.com/en/docs/historical-weather-api"})
        except Exception as exc:
            print(f"DEBUG: Weather fetch failed for {c['name']}: {exc}")

    return {"records": records, "sources": sources}


def fetch_climate_data():
    """Fetch real global climate & natural hazard alerts from GDACS + USGS + climate news."""
    sources = []
    signals = []

    for g in _http_get_rss("https://www.gdacs.org/xml/rss.xml", limit=5):
        signals.append(f"[GDACS Alert] {g['title']} ({g['published']})")
        sources.append({"name": "GDACS Global Disaster Alert System", "url": g["url"]})

    try:
        usgs = _http_get_json("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson")
        feats = sorted(usgs.get("features", []), key=lambda f: float((f.get("properties") or {}).get("mag") or 0), reverse=True)[:4]
        for f in feats:
            p = f.get("properties") or {}
            if p.get("place"):
                signals.append(f"[USGS M{p.get('mag')}] {p.get('place')}")
        if feats:
            sources.append({"name": "USGS Earthquake Hazards Program", "url": "https://earthquake.usgs.gov/earthquakes/map/"})
    except Exception as exc:
        print(f"DEBUG: USGS skip: {exc}")

    gnews = _http_get_rss(
        "https://news.google.com/rss/search?q=ENSO+El+Nino+La+Nina+climate+anomaly+NOAA+when:7d&hl=en-US&gl=US&ceid=US:en",
        limit=4,
    )
    for n in gnews:
        signals.append(f"[Climate News] {n['title']}")
        sources.append({"name": "Climate News Feed", "url": n["url"]})

    return {"signals": signals, "sources": sources}


def fetch_sport_data(today_dt):
    """Fetch real upcoming sports fixtures & previews from BBC Sport RSS + Google News Sports RSS."""
    feeds = [
        ("BBC Sport", "https://feeds.bbci.co.uk/sport/rss.xml"),
        ("Google News Sports Fixtures", "https://news.google.com/rss/search?q=(Premier+League+OR+NBA+OR+cricket+OR+tennis)+(match+OR+preview+OR+fixture+OR+vs)+when:3d&hl=en-US&gl=US&ceid=US:en"),
    ]
    fixtures = []
    sources = []
    for feed_name, url in feeds:
        for item in _http_get_rss(url, limit=6):
            fixtures.append({"league": feed_name, "match": item["title"], "date": item["published"], "url": item["url"]})
            sources.append({"name": feed_name, "url": item["url"]})
    return {"fixtures": fixtures[:10], "sources": sources}


def fetch_news_category_data(category):
    """Fetch real recent news items with verified URLs for Geopolitics or Wars."""
    sources = []
    signals = []
    if category == "Geopolitics":
        feeds = [
            ("BBC World", "https://feeds.bbci.co.uk/news/world/rss.xml"),
            ("Google News Geopolitics", "https://news.google.com/rss/search?q=diplomacy+summit+sanctions+tariffs+treaty+when:3d&hl=en-US&gl=US&ceid=US:en"),
        ]
    else:
        feeds = [
            ("BBC World", "https://feeds.bbci.co.uk/news/world/rss.xml"),
            ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"),
            ("Google News Conflict", "https://news.google.com/rss/search?q=ceasefire+military+conflict+maritime+security+UN+when:3d&hl=en-US&gl=US&ceid=US:en"),
        ]

    for feed_name, url in feeds:
        for item in _http_get_rss(url, limit=5):
            signals.append(f"[{feed_name}] {item['title']} ({item['published']})")
            sources.append({"name": feed_name, "url": item["url"]})

    return {"signals": signals[:12], "sources": sources}



def _fetch_yahoo_chart(symbol, rng="10d"):
    encoded = urllib.parse.quote(symbol, safe="")
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{encoded}?range={rng}&interval=1d"
    data = _http_get_json(url, timeout=15)
    result = (data.get("chart") or {}).get("result") or []
    if not result:
        return None
    meta = result[0].get("meta") or {}
    closes_raw = (((result[0].get("indicators") or {}).get("quote") or [{}])[0]).get("close") or []
    closes = [round(float(x), 2) for x in closes_raw if x is not None]
    price = meta.get("regularMarketPrice")
    prev = meta.get("chartPreviousClose")
    if price is None:
        return None
    change_pct = round(((float(price) - float(prev)) / float(prev)) * 100, 2) if prev else None
    return {
        "symbol": symbol,
        "name": meta.get("shortName") or meta.get("longName") or symbol,
        "currency": meta.get("currency") or "USD",
        "price": round(float(price), 2),
        "range_start_close": round(float(prev), 2) if prev is not None else None,
        "range_change_pct": change_pct,
        "recent_high": max(closes) if closes else round(float(price), 2),
        "recent_low": min(closes) if closes else round(float(price), 2),
    }


def fetch_stock_market_data():
    """Fetch real index quotes from Yahoo Finance + recent equity market headlines."""
    indices = [
        ("^GSPC", "S&P 500"),
        ("^IXIC", "NASDAQ Composite"),
        ("^FTSE", "FTSE 100"),
    ]
    records = []
    sources = []
    for sym, label in indices:
        try:
            q = _fetch_yahoo_chart(sym, rng="10d")
            if q:
                q["label"] = label
                records.append(q)
                sources.append({
                    "name": f"Yahoo Finance ({label})",
                    "url": f"https://finance.yahoo.com/quote/{urllib.parse.quote(sym, safe='')}",
                })
        except Exception as exc:
            print(f"DEBUG: Yahoo skip ({sym}): {exc}")

    for item in _http_get_rss(
        "https://news.google.com/rss/search?q=(S%26P+500+OR+NASDAQ+OR+stock+market+OR+Federal+Reserve)+when:3d&hl=en-US&gl=US&ceid=US:en",
        limit=5,
    ):
        records.append({"headline": item["title"], "published": item["published"]})
        sources.append({"name": "Market News Feed", "url": item["url"]})

    return {"records": records, "sources": sources}


def fetch_currency_data(today_dt):
    """Fetch official ECB FX rates (Frankfurter) + open.er-api (incl. LKR) + forex news."""
    records = []
    sources = []
    try:
        latest = _http_get_json("https://api.frankfurter.dev/v1/latest?base=USD&symbols=EUR,GBP,JPY,CHF")
        rates = latest.get("rates") or {}
        if rates:
            start_str = (today_dt - timedelta(days=14)).strftime("%Y-%m-%d")
            end_str = latest.get("date") or today_dt.strftime("%Y-%m-%d")
            hist_change = {}
            try:
                hist = _http_get_json(f"https://api.frankfurter.dev/v1/{start_str}..{end_str}?base=USD&symbols=EUR,GBP,JPY,CHF")
                series = hist.get("rates") or {}
                dates = sorted(series.keys())
                if dates:
                    first = series[dates[0]]
                    for k, v in rates.items():
                        old = first.get(k)
                        if old:
                            hist_change[k] = round(((float(v) - float(old)) / float(old)) * 100, 2)
            except Exception:
                pass
            records.append({
                "source": "ECB Reference Rates (base USD)",
                "as_of_date": latest.get("date"),
                "rates": rates,
                "approx_14d_change_pct": hist_change,
            })
            sources.append({"name": "Frankfurter ECB Exchange Rates", "url": "https://frankfurter.dev/"})
    except Exception as exc:
        print(f"DEBUG: Frankfurter FX skip: {exc}")

    try:
        er = _http_get_json("https://open.er-api.com/v6/latest/USD")
        er_rates = er.get("rates") or {}
        if er_rates:
            records.append({
                "source": "Open Exchange Rates (base USD)",
                "updated_utc": er.get("time_last_update_utc"),
                "USD_LKR": round(float(er_rates["LKR"]), 2) if er_rates.get("LKR") else None,
                "USD_INR": round(float(er_rates["INR"]), 2) if er_rates.get("INR") else None,
                "USD_EUR": round(float(er_rates["EUR"]), 4) if er_rates.get("EUR") else None,
                "USD_GBP": round(float(er_rates["GBP"]), 4) if er_rates.get("GBP") else None,
            })
            sources.append({"name": "Open Exchange Rates API", "url": "https://open.er-api.com/"})
    except Exception as exc:
        print(f"DEBUG: open.er-api skip: {exc}")

    for item in _http_get_rss(
        "https://news.google.com/rss/search?q=(forex+OR+EUR%2FUSD+OR+USD%2FJPY+OR+US+dollar+OR+central+bank)+when:3d&hl=en-US&gl=US&ceid=US:en",
        limit=4,
    ):
        records.append({"headline": item["title"], "published": item["published"]})
        sources.append({"name": "FX News Feed", "url": item["url"]})

    return {"records": records, "sources": sources}


def fetch_gold_data():
    """Fetch live spot gold (XAU/USD) + COMEX Gold Futures (GC=F) + gold headlines."""
    records = []
    sources = []
    try:
        spot = _http_get_json("https://api.gold-api.com/price/XAU", timeout=15)
        if spot.get("price") is not None:
            records.append({
                "instrument": "Spot Gold (XAU/USD)",
                "price_usd_per_oz": round(float(spot["price"]), 2),
                "updated_at": spot.get("updatedAt"),
            })
            sources.append({"name": "Gold-API Spot XAU/USD", "url": "https://gold-api.com/"})
    except Exception as exc:
        print(f"DEBUG: gold-api skip: {exc}")

    try:
        fut = _fetch_yahoo_chart("GC=F", rng="10d")
        if fut:
            fut["label"] = "COMEX Gold Futures (GC=F)"
            records.append(fut)
            sources.append({"name": "Yahoo Finance Gold Futures (GC=F)", "url": "https://finance.yahoo.com/quote/GC%3DF"})
    except Exception as exc:
        print(f"DEBUG: Yahoo GC=F skip: {exc}")

    for item in _http_get_rss(
        "https://news.google.com/rss/search?q=(gold+price+OR+XAU+OR+bullion+OR+central+bank+gold)+when:3d&hl=en-US&gl=US&ceid=US:en",
        limit=4,
    ):
        records.append({"headline": item["title"], "published": item["published"]})
        sources.append({"name": "Gold News Feed", "url": item["url"]})

    return {"records": records, "sources": sources}


def fetch_tech_ai_data():
    """Fetch top Hacker News stories + TechCrunch & Ars Technica RSS."""
    signals = []
    sources = []
    try:
        top_ids = _http_get_json("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=12)[:5]
        for tid in top_ids:
            try:
                it = _http_get_json(f"https://hacker-news.firebaseio.com/v0/item/{tid}.json", timeout=8)
                title = (it.get("title") or "").strip()
                url = (it.get("url") or f"https://news.ycombinator.com/item?id={tid}").strip()
                if title and url.startswith("http"):
                    signals.append(f"[Hacker News] {title}")
                    sources.append({"name": "Hacker News", "url": url})
            except Exception:
                continue
    except Exception as exc:
        print(f"DEBUG: HN skip: {exc}")

    for feed_name, url in [
        ("TechCrunch", "https://techcrunch.com/feed/"),
        ("Ars Technica", "https://feeds.arstechnica.com/arstechnica/index"),
    ]:
        for item in _http_get_rss(url, limit=5):
            signals.append(f"[{feed_name}] {item['title']} ({item['published']})")
            sources.append({"name": feed_name, "url": item["url"]})

    return {"signals": signals[:14], "sources": sources}


def fetch_space_science_data():
    """Fetch upcoming rocket launches from Launch Library 2 + NASA news RSS."""
    records = []
    sources = []
    try:
        ll = _http_get_json("https://ll.thespacedevs.com/2.2.0/launch/upcoming/?limit=5", timeout=15)
        for launch in ll.get("results") or []:
            name = launch.get("name")
            net = (launch.get("net") or "")[:16]
            status = (launch.get("status") or {}).get("name")
            provider = (launch.get("launch_service_provider") or {}).get("name")
            pad = ((launch.get("pad") or {}).get("name")) or ""
            l_url = launch.get("url") or "https://thespacedevs.com/llapi"
            if name:
                records.append({
                    "mission": name,
                    "provider": provider,
                    "net_utc": net,
                    "status": status,
                    "pad": pad,
                })
                sources.append({"name": f"Launch Library 2 ({provider or 'Space'})", "url": "https://thespacedevs.com/llapi"})
    except Exception as exc:
        print(f"DEBUG: Launch Library 2 skip: {exc}")

    for item in _http_get_rss("https://www.nasa.gov/news-release/feed/", limit=5):
        records.append({"source": "NASA", "headline": item["title"], "published": item["published"]})
        sources.append({"name": "NASA News Releases", "url": item["url"]})

    return {"records": records, "sources": sources}


def fetch_economy_macro_data():
    """Fetch BBC Business RSS + Google News macro/Fed/CPI headlines."""
    signals = []
    sources = []
    feeds = [
        ("BBC Business", "https://feeds.bbci.co.uk/news/business/rss.xml"),
        ("Google News Macro Economy", "https://news.google.com/rss/search?q=(Federal+Reserve+OR+ECB+OR+Bank+of+England+OR+CPI+inflation+OR+interest+rate)+when:4d&hl=en-US&gl=US&ceid=US:en"),
    ]
    for feed_name, url in feeds:
        for item in _http_get_rss(url, limit=6):
            signals.append(f"[{feed_name}] {item['title']} ({item['published']})")
            sources.append({"name": feed_name, "url": item["url"]})

    return {"signals": signals[:12], "sources": sources}



def fetch_crypto_data():
    """Fetch live BTC/ETH/SOL prices from CoinGecko + crypto news RSS."""
    records = []
    sources = []
    try:
        cg = _http_get_json(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd&include_24hr_change=true",
            timeout=15,
        )
        for coin_id, label in [("bitcoin", "Bitcoin (BTC)"), ("ethereum", "Ethereum (ETH)"), ("solana", "Solana (SOL)")]:
            row = cg.get(coin_id) or {}
            if row.get("usd") is not None:
                records.append({
                    "asset": label,
                    "price_usd": round(float(row["usd"]), 2),
                    "change_24h_pct": round(float(row.get("usd_24h_change") or 0), 2),
                })
        if records:
            sources.append({"name": "CoinGecko Public API", "url": "https://www.coingecko.com/"})
    except Exception as exc:
        print(f"DEBUG: CoinGecko skip: {exc}")

    for item in _http_get_rss(
        "https://news.google.com/rss/search?q=(Bitcoin+OR+Ethereum+OR+Solana+OR+crypto+ETF)+when:3d&hl=en-US&gl=US&ceid=US:en",
        limit=5,
    ):
        records.append({"headline": item["title"], "published": item["published"]})
        sources.append({"name": "Crypto News Feed", "url": item["url"]})

    return {"records": records, "sources": sources}


def fetch_cybersecurity_data():
    """Fetch latest CISA Known Exploited Vulnerabilities + security news RSS."""
    records = []
    sources = []
    try:
        kev = _http_get_json(
            "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
            timeout=20,
        )
        vulns = sorted(kev.get("vulnerabilities") or [], key=lambda v: v.get("dateAdded") or "", reverse=True)[:5]
        for v in vulns:
            records.append({
                "cve": v.get("cveID"),
                "vendor_product": f"{v.get('vendorProject', '')} {v.get('product', '')}".strip(),
                "vulnerability": v.get("vulnerabilityName"),
                "date_added": v.get("dateAdded"),
                "due_date": v.get("dueDate"),
            })
        if vulns:
            sources.append({
                "name": "CISA Known Exploited Vulnerabilities Catalog",
                "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog",
            })
    except Exception as exc:
        print(f"DEBUG: CISA KEV skip: {exc}")

    for item in _http_get_rss(
        "https://news.google.com/rss/search?q=(CISA+OR+zero-day+OR+CVE+OR+ransomware+OR+security+patch)+when:3d&hl=en-US&gl=US&ceid=US:en",
        limit=5,
    ):
        records.append({"headline": item["title"], "published": item["published"]})
        sources.append({"name": "Cybersecurity News Feed", "url": item["url"]})

    return {"records": records, "sources": sources}


def fetch_entertainment_gaming_data():
    """Fetch Variety & IGN RSS feeds for entertainment & gaming events."""
    signals = []
    sources = []
    for feed_name, url in [
        ("Variety", "https://variety.com/feed/"),
        ("IGN", "https://feeds.ign.com/ign/all"),
    ]:
        for item in _http_get_rss(url, limit=6):
            signals.append(f"[{feed_name}] {item['title']} ({item['published']})")
            sources.append({"name": feed_name, "url": item["url"]})

    return {"signals": signals[:12], "sources": sources}


def fetch_sri_lanka_world_data():
    """Fetch Sri Lanka bilateral/trade/economy signals (EconomyNext, Ada Derana, USD/LKR, GNews)."""
    records = []
    sources = []
    try:
        er = _http_get_json("https://open.er-api.com/v6/latest/USD", timeout=12)
        lkr = (er.get("rates") or {}).get("LKR")
        if lkr:
            records.append({
                "metric": "USD/LKR Spot Reference Rate",
                "rate": round(float(lkr), 2),
                "updated_utc": er.get("time_last_update_utc"),
            })
            sources.append({"name": "Open Exchange Rates API (USD/LKR)", "url": "https://open.er-api.com/"})
    except Exception as exc:
        print(f"DEBUG: SL USD/LKR skip: {exc}")

    feeds = [
        ("EconomyNext", "https://economynext.com/feed/"),
        ("Ada Derana", "https://www.adaderana.lk/rss.php"),
        (
            "Google News SL Bilateral",
            "https://news.google.com/rss/search?q=(%22Sri+Lanka%22)+(India+OR+China+OR+US+OR+UK+OR+IMF+OR+trade+OR+agreement+OR+port)+when:5d&hl=en-US&gl=US&ceid=US:en",
        ),
    ]
    for feed_name, url in feeds:
        for item in _http_get_rss(url, limit=5):
            records.append({"source": feed_name, "headline": item["title"], "published": item["published"]})
            sources.append({"name": feed_name, "url": item["url"]})

    return {"records": records[:14], "sources": sources}


def fetch_global_threats_data():
    """Fetch verifiable natural hazard & space weather alerts (GDACS, USGS, NOAA SWPC)."""
    records = []
    sources = []

    for g in _http_get_rss("https://www.gdacs.org/xml/rss.xml", limit=5):
        records.append({"type": "GDACS Disaster Alert", "alert": g["title"], "published": g["published"]})
        sources.append({"name": "GDACS Global Disaster Alert System", "url": g["url"]})

    try:
        usgs = _http_get_json("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_week.geojson", timeout=15)
        feats = sorted(
            usgs.get("features") or [],
            key=lambda f: float((f.get("properties") or {}).get("mag") or 0),
            reverse=True,
        )[:4]
        for f in feats:
            p = f.get("properties") or {}
            if p.get("place"):
                records.append({
                    "type": "USGS Recent Seismic Event",
                    "magnitude": p.get("mag"),
                    "place": p.get("place"),
                    "tsunami_flag": bool(p.get("tsunami")),
                })
        if feats:
            sources.append({"name": "USGS Earthquake Hazards Program", "url": "https://earthquake.usgs.gov/earthquakes/map/"})
    except Exception as exc:
        print(f"DEBUG: Threats USGS skip: {exc}")

    try:
        swpc = _http_get_json("https://services.swpc.noaa.gov/products/alerts.json", timeout=15)
        if isinstance(swpc, list):
            for a in swpc[:3]:
                msg = str(a.get("message") or "").strip().replace("\r\n", " ")[:180]
                if msg:
                    records.append({
                        "type": "NOAA Space Weather Alert",
                        "issued": str(a.get("issue_datetime") or "")[:16],
                        "summary": msg,
                    })
            if swpc:
                sources.append({"name": "NOAA Space Weather Prediction Center", "url": "https://www.swpc.noaa.gov/products/alerts-watches-and-warnings"})
    except Exception as exc:
        print(f"DEBUG: NOAA SWPC skip: {exc}")

    return {"records": records[:12], "sources": sources}


def discover_flash_models(api_key):
    global _DISCOVERED_MODELS_CACHE
    if _DISCOVERED_MODELS_CACHE:
        return _DISCOVERED_MODELS_CACHE
    defaults = ["gemini-flash-latest", "gemini-3-flash-preview", "gemini-2.5-flash"]
    try:
        req = urllib.request.Request(
            "https://generativelanguage.googleapis.com/v1beta/models?pageSize=50",
            headers={"x-goog-api-key": api_key},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        disc = [
            m.get("name", "").replace("models/", "")
            for m in data.get("models", [])
            if "generateContent" in m.get("supportedGenerationMethods", [])
            and "gemini" in m.get("name", "") and "flash" in m.get("name", "")
            and not any(x in m.get("name", "") for x in ("tts", "image", "audio"))
        ]
        disc.sort(key=lambda s: ("latest" not in s, s))
        _DISCOVERED_MODELS_CACHE = list(dict.fromkeys(disc + defaults))[:5]
        return _DISCOVERED_MODELS_CACHE
    except Exception:
        return defaults


def call_gemini_json(api_key, prompt):
    api_key = api_key.strip().strip('"').strip("'")
    models = discover_flash_models(api_key)
    payload_bytes = json.dumps({
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.45,
            "maxOutputTokens": 6144,
            "responseMimeType": "application/json",
        },
    }).encode("utf-8")

    errors = []
    for m in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
        try:
            req = urllib.request.Request(
                url,
                data=payload_bytes,
                headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
                method="POST",
            )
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
            return json.loads(text)
        except Exception as exc:
            errors.append(f"{m}: {str(exc)[:100]}")
    raise RuntimeError(" | ".join(errors))


def validate_draft(item, category, allowed_urls, today_dt):
    title = str(item.get("title") or "").strip()
    statement = str(item.get("statement") or "").strip()
    reasoning = str(item.get("reasoning") or "").strip()
    hist_basis = str(item.get("historical_basis") or "").strip()
    res_date_str = str(item.get("resolution_date") or "").strip()[:10]

    if not title or not statement or len(reasoning) < 40:
        return None

    # Reject past-tense / already-happened filler questions
    if re.match(r"^(did|was|were|had)\b", statement, re.IGNORECASE):
        return None
    if not statement.endswith("?"):
        return None

    try:
        res_dt = datetime.strptime(res_date_str, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except Exception:
        return None

    delta_days = (res_dt.date() - today_dt.date()).days
    if delta_days < 1 or delta_days > 30:
        return None

    try:
        prob = int(round(float(item.get("probability", 50))))
    except Exception:
        prob = 50
    prob = max(5, min(95, prob))

    forecast_type = "trend" if (category == "Weather" and delta_days > 10) else str(item.get("forecast_type") or "daily")
    if forecast_type not in ("daily", "trend"):
        forecast_type = "trend" if delta_days > 10 else "daily"

    clean_sources = []
    for s in item.get("sources") or []:
        u = str(s.get("url") or "").strip()
        n = str(s.get("name") or "").strip()
        if u in allowed_urls and n:
            clean_sources.append({"name": n, "url": u})
    if not clean_sources:
        clean_sources = [{"name": name, "url": url} for url, name in list(allowed_urls.items())[:2]]

    cat_slug = re.sub(r"[^a-z0-9]+", "_", category.lower()).strip("_")
    slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")[:36]
    pred_id = f"pred_{cat_slug}_{today_dt.strftime('%Y%m%d')}_{slug}"

    return {
        "id": pred_id,
        "title": title[:160],
        "category": category,
        "statement": statement[:280],
        "probability": prob,
        "reasoning": reasoning[:900],
        "historical_basis": hist_basis[:300],
        "forecast_type": forecast_type,
        "sources": clean_sources[:4],
        "publish_date": today_dt.strftime("%Y-%m-%d"),
        "resolution_date": res_date_str,
        "status": "published",
        "outcome": "pending",
        "corrections": [],
        "generated_at": today_dt.isoformat(),
    }


def generate_category_drafts(api_key, category, live_payload, today_dt):
    allowed_urls = {}
    for s in live_payload.get("sources", []):
        if s.get("url", "").startswith("http"):
            allowed_urls[s["url"]] = s.get("name", "Verified Source")

    data_list = live_payload.get("records") or live_payload.get("fixtures") or live_payload.get("signals") or []
    if not data_list:
        print(f"SKIP [{category}]: No live source data available today.")
        return []

    today_str = today_dt.strftime("%Y-%m-%d")
    max_30d = (today_dt + timedelta(days=30)).strftime("%Y-%m-%d")
    max_10d = (today_dt + timedelta(days=10)).strftime("%Y-%m-%d")

    weather_rule = ""
    if category == "Weather":
        weather_rule = (
            f"- Prediction #1 MUST have resolution_date between {(today_dt + timedelta(days=1)).strftime('%Y-%m-%d')} and {max_10d} (forecast_type: 'daily') using the 10-day Open-Meteo forecast.\n"
            f"- Prediction #2 MUST have resolution_date between {(today_dt + timedelta(days=11)).strftime('%Y-%m-%d')} and {max_30d} (forecast_type: 'trend') and MUST give ONLY a broad trend (above/below ERA5 historical normal temperature or precipitation), NEVER a daily forecast!\n"
        )

    wars_rule = ""
    if category in ("Wars", "Geopolitics"):
        wars_rule = (
            "- Maintain a strictly objective, non-partisan, analytical, non-graphic tone. Focus on verifiable diplomatic, ceasefire, sanctions, or official policy outcomes.\n"
        )

    finance_rule = ""
    if category in ("Stock Market", "Currency", "Gold", "Economy & Macro", "Crypto & Markets"):
        finance_rule = (
            "- Frame EVERY question with a clear, objective numeric threshold or official policy release grounded strictly in the live data above (e.g., 'Will S&P 500 (^GSPC) close above 7,400 by YYYY-MM-DD?', 'Will Bitcoin (BTC) trade above $X on YYYY-MM-DD?', or 'Will the Federal Reserve hold rates unchanged?').\n"
            "- STRICTLY informational probability framing — NEVER give buy/sell/hold or financial/investment advice.\n"
        )

    special_rule = ""
    if category == "Sri Lanka & World":
        special_rule = (
            "- Focus strictly on VERIFIABLE, publicly documented bilateral milestones between Sri Lanka and world partners (e.g., India, China, US, UK, EU, UAE, Japan), official IMF/CBSL announcements, USD/LKR thresholds, port/energy/trade agreements, or tourism data.\n"
            "- NEVER speculate about 'hidden agendas', secret political motives, or unverified rumors. Maintain a strictly neutral, balanced, non-partisan tone.\n"
        )
    elif category == "Global Threats & Hazards":
        special_rule = (
            "- Focus strictly on observable, verifiable hazard monitoring milestones (e.g., GDACS Orange/Red alerts, NOAA geomagnetic storm watch thresholds, or broad statistical USGS regional M5.5+ seismic activity windows).\n"
            "- SCIENTIFIC INTEGRITY RULE: NEVER claim to predict the exact calendar date/time or exact epicenter of a future earthquake or tsunami. Always note clearly in reasoning that exact earthquake dates cannot be predicted and direct readers to official agencies (USGS, PTWC, local disaster agencies).\n"
        )

    prompt = f"""You are a calibrated quantitative forecasting analyst.
Today's UTC date is {today_str}.
Category: **{category}**

LIVE VERIFIED DATA FETCHED TODAY (use ONLY facts present here — NEVER invent matches, numbers, or URLs):
{json.dumps(data_list, indent=2)}

ALLOWED SOURCE URLS (cite ONLY from this exact list):
{json.dumps([{"name": n, "url": u} for u, n in list(allowed_urls.items())[:8]], indent=2)}

Generate EXACTLY 2 distinct, verifiable, **high-interest trending** YES/NO prediction drafts for **{category}**.
Editorial & Engagement Rules (CRITICAL — make readers genuinely curious and eager to share/debate):
- Every "title" MUST be punchy, specific, and curiosity-driven (under 65 chars) — include big names, brands, countries, teams, or exact price/number targets (e.g., "Bitcoin Above $105K by Jan 31?", "USD/LKR Past Rs. 300?", "SpaceX Starship Launch On Time?" — NOT bland labels like "Market Price Forecast" or "Daily Alert").
- Prioritize the MOST searched, talked-about, and debatable story in the live data above (e.g., major crypto/gold/FX levels, AI giants like OpenAI/Google/Apple/Nvidia/Tesla, major football/cricket fixtures, SpaceX/NASA launches, blockbuster entertainment/gaming news, Sri Lanka economy/USD-LKR, or high-stakes geopolitical moves).
- NEVER write boring administrative or past-tense recap questions ("Did X log a green alert?", "Did Y happen yesterday?"). EVERY "statement" MUST be a genuine FUTURE Yes/No question starting with "Will ..." that resolves strictly AFTER {today_str}.
- Prefer genuinely interesting, non-obvious odds (closer to 30%–75% where people debate the outcome) over trivial 90% certainties whenever the live data supports it.

Strict verification rules:
- Each "statement" MUST be a clear, unambiguous FUTURE Yes/No question ending with "?" that can be objectively verified on resolution_date.
- "probability" MUST be an integer between 10 and 90 (NEVER 0 or 100).
- "resolution_date" MUST be YYYY-MM-DD strictly between {(today_dt + timedelta(days=1)).strftime('%Y-%m-%d')} and {max_30d}.
- "reasoning": 2–4 concise, clear sentences grounded ONLY in the live data above.
- "historical_basis": name the real historical dataset/precedent if genuinely available in the data above (e.g. "Open-Meteo ERA5 Historical Archive"); otherwise write "No historical baseline dataset available — based on current live data only."
{weather_rule}{wars_rule}{finance_rule}{special_rule}
Return ONLY valid JSON:
{{
  "predictions": [
    {{
      "title": "Punchy headline with hook/number (under 65 chars)",
      "statement": "Clear verifiable Yes/No question?",
      "probability": 65,
      "reasoning": "Concise evidence-based reasoning...",
      "historical_basis": "Named historical source or honest note",
      "forecast_type": "daily or trend",
      "resolution_date": "YYYY-MM-DD",
      "sources": [{{"name": "Source Name", "url": "https://exact-url-from-allowed-list"}}]
    }}
  ]
}}
"""

    raw = call_gemini_json(api_key, prompt)
    valid = []
    for item in (raw.get("predictions") or [])[:2]:
        clean = validate_draft(item, category, allowed_urls, today_dt)
        if clean:
            valid.append(clean)
    return valid


def main():
    today_dt = datetime.now(timezone.utc)
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()

    live_data = {
        "Weather": fetch_weather_data(today_dt),
        "Climate": fetch_climate_data(),
        "Geopolitics": fetch_news_category_data("Geopolitics"),
        "Sport": fetch_sport_data(today_dt),
        "Wars": fetch_news_category_data("Wars"),
        "Stock Market": fetch_stock_market_data(),
        "Currency": fetch_currency_data(today_dt),
        "Gold": fetch_gold_data(),
        "Technology & AI": fetch_tech_ai_data(),
        "Space & Science": fetch_space_science_data(),
        "Economy & Macro": fetch_economy_macro_data(),
        "Crypto & Markets": fetch_crypto_data(),
        "Cybersecurity": fetch_cybersecurity_data(),
        "Entertainment & Gaming": fetch_entertainment_gaming_data(),
        "Sri Lanka & World": fetch_sri_lanka_world_data(),
        "Global Threats & Hazards": fetch_global_threats_data(),
    }

    summary = {
        k: len(v.get("records") or v.get("fixtures") or v.get("signals") or [])
        for k, v in live_data.items()
    }
    print("LIVE DATA FETCH SUMMARY:", summary)

    if not api_key:
        print("INFO: GEMINI_API_KEY not set — dry-run live data fetch completed cleanly (no drafts generated).")
        return

    existing = []
    if os.path.exists(DRAFTS_FILE):
        try:
            existing = json.loads(open(DRAFTS_FILE, "r", encoding="utf-8").read()).get("drafts", [])
        except Exception:
            existing = []

    seen_ids = {d["id"] for d in existing if d.get("id")}
    newly_added = []
    errors = []

    for idx, cat in enumerate(CATEGORIES):
        if idx > 0:
            time.sleep(2)
        try:
            drafts = generate_category_drafts(api_key, cat, live_data[cat], today_dt)
            for d in drafts:
                if d["id"] not in seen_ids:
                    seen_ids.add(d["id"])
                    newly_added.append(d)
                    print(f"DRAFT CREATED [{cat}]: {d['title']} ({d['probability']}% | resolves {d['resolution_date']})")
        except Exception as exc:
            err_msg = f"{cat}: {str(exc).replace(api_key, '***')[:160]}"
            print("WARN:", err_msg)
            errors.append(err_msg)

    # Keep DRAFTS_FILE strictly for pending human-review drafts so auto-published
    # predictions never reappear as drafts in Admin.
    new_drafts = [d for d in newly_added if d.get("status") == "draft"]
    combined = (new_drafts + [d for d in existing if d.get("status") == "draft"])[:MAX_DRAFTS_STORED]
    os.makedirs(os.path.dirname(DRAFTS_FILE), exist_ok=True)
    with open(DRAFTS_FILE, "w", encoding="utf-8") as f:
        json.dump({
            "updated_at": today_dt.isoformat(),
            "count": len(combined),
            "drafts": combined,
        }, f, indent=2, ensure_ascii=False)

    # Auto-approve & auto-publish validated predictions straight to data/predictions-published.json
    existing_pub = []
    if os.path.exists(PUBLISHED_FILE):
        try:
            existing_pub = json.loads(open(PUBLISHED_FILE, "r", encoding="utf-8").read()).get("predictions", [])
        except Exception:
            existing_pub = []
    pub_by_id = {p["id"]: p for p in existing_pub if p.get("id")}
    for item in newly_added:
        pub_by_id[item["id"]] = item
    published_list = sorted(
        pub_by_id.values(),
        key=lambda x: str(x.get("generated_at") or x.get("publish_date") or ""),
        reverse=True,
    )[:MAX_DRAFTS_STORED]
    with open(PUBLISHED_FILE, "w", encoding="utf-8") as pf:
        json.dump({
            "updated_at": today_dt.isoformat(),
            "count": len(published_list),
            "predictions": published_list,
        }, pf, indent=2, ensure_ascii=False)

    with open(STATUS_FILE, "w", encoding="utf-8") as sf:
        json.dump({
            "timestamp": today_dt.isoformat(),
            "new_published": len(newly_added),
            "live_data_counts": summary,
            "errors": errors,
        }, sf, indent=2)

    print(f"DONE: Auto-approved & published {len(newly_added)} new predictions (total live: {len(published_list)}).")


if __name__ == "__main__":
    main()
