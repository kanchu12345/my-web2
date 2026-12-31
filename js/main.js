
/* ── Safe Reveal & Instant Visibility ──────────────── */
function triggerSafeReveal() {
  document.querySelectorAll('.reveal').forEach(function(el) {
    el.classList.add('visible');
    el.style.opacity = '1';
    el.style.transform = 'none';
  });
}
document.addEventListener('DOMContentLoaded', triggerSafeReveal);
window.addEventListener('load', triggerSafeReveal);
setTimeout(triggerSafeReveal, 100);
setTimeout(triggerSafeReveal, 500);

/* ═══════════════════════════════════════════════════
   main.js — Portfolio animations, nav, Firebase data
═══════════════════════════════════════════════════ */
'use strict';

/* ── Kinetic text animation ─────────────────────── */
(function initKinetic(){
  const el=document.getElementById('kineticText');
  if(!el)return;
  // reveal on load
  setTimeout(()=>el.classList.add('animate'),300);
  // scroll stretch effect
  let lastY=0;
  window.addEventListener('scroll',function(){
    const y=window.scrollY;
    const diff=y-lastY;lastY=y;
    el.querySelectorAll('.l').forEach(function(l,i){
      const skew=Math.min(Math.max(diff*-0.3,-8),8);
      const scaleY=1+Math.abs(diff)*0.002;
      l.style.transform=`skewX(${skew}deg) scaleY(${Math.min(scaleY,1.08)})`;
      l.style.transitionDuration='.6s';
    });
  },{passive:true});
})();

/* ── Navigation scroll state ────────────────────── */
(function initNav(){
  const nav=document.getElementById('mainNav');
  if(!nav)return;
  const onScroll=function(){
    nav.classList.toggle('scrolled',window.scrollY>40);
  };
  window.addEventListener('scroll',onScroll,{passive:true});
  onScroll();
  // NOTE: Mobile hamburger toggle is handled exclusively by components.js
  // to prevent duplicate event listeners causing double-toggle on Android.
})();

/* ── Scroll reveal ──────────────────────────────── */
(function initReveal(){
  const io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){en.target.classList.add('visible');io.unobserve(en.target);}
    });
  },{threshold:0.12});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
})();

/* ── Modal ──────────────────────────────────────── */
const modal=document.getElementById('projModal');
const modalClose=document.getElementById('modalClose');
function openModal(data){
  document.getElementById('modalImg').src=data.image||'';
  document.getElementById('modalImg').alt=data.title||'';
  document.getElementById('modalTag').textContent=data.category||'';
  document.getElementById('modalTitle').textContent=data.title||'';
  document.getElementById('modalDesc').textContent=data.description||'';
  modal.classList.add('open');
  document.body.style.overflow='hidden';
}
function closeModal(){
  modal.classList.remove('open');
  document.body.style.overflow='';
}
if(modalClose) modalClose.addEventListener('click',closeModal);
if(modal) modal.addEventListener('click',function(e){if(e.target===modal)closeModal();});
document.addEventListener('keydown',function(e){if(e.key==='Escape')closeModal();});

/* ── Toast notification ─────────────────────────── */
function showToast(msg){
  let t=document.querySelector('.toast');
  if(!t){
    t=document.createElement('div');t.className='toast';
    t.innerHTML='<div class="toast-dot"></div><span></span>';
    document.body.appendChild(t);
  }
  t.querySelector('span').textContent=msg;
  t.classList.add('show');
  setTimeout(()=>t.classList.remove('show'),3500);
}

/* ── Unified Project Card Generator ───────────────── */
function makeProjectCard(p){
  const card = document.createElement('a');
  card.href = p.url || '#';
  if (p.url) {
    card.target = '_blank';
    card.rel = 'noopener';
  }
  card.className = 'browser-mockup-card reveal';

  const safeImage = (p.image || '').replace(/["'<>]/g, '');
  const prefix = typeof rootPath === 'function' ? rootPath() : '';
  const resolvedImg = (safeImage && !safeImage.startsWith('http') && !safeImage.startsWith('/') && !safeImage.startsWith('data:')) ? prefix + safeImage : safeImage;
  const previewSrc = resolvedImg || (p.url ? 'https://s0.wp.com/mshots/v1/' + encodeURIComponent(p.url) + '?w=800&h=500' : '');
  
  const cleanDomain = (p.url || 'infiniteweb.dev').replace(/^https?:\/\//, '').replace(/^www\./, '').split('/')[0];

  const badgeHtml = p.featured
    ? `<div class="mockup-live-badge" style="color:#facc15; border-color:rgba(250,204,21,0.4);">
        <span>⭐</span>
        <span>Featured</span>
      </div>`
    : `<div class="mockup-live-badge">
        <span class="mockup-live-dot"></span>
        <span>Live & Active</span>
      </div>`;

  card.innerHTML = `
    <div class="mockup-chrome">
      <div class="mockup-dots">
        <span class="mockup-dot red"></span>
        <span class="mockup-dot yellow"></span>
        <span class="mockup-dot green"></span>
      </div>
      <div class="mockup-url-pill">
        <span class="mockup-chrome-lock"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg></span>
        <span>${cleanDomain}</span>
      </div>
      <div style="color:#94a3b8; font-size:12px;">↗</div>
    </div>
    <div class="mockup-img-wrap">
      <img src="${previewSrc}" alt="${p.title || 'Project'} Website Preview" width="800" height="500" loading="lazy" decoding="async" onerror="this.style.display='none'">
      ${badgeHtml}
    </div>
    <div class="mockup-body">
      <h3 class="mockup-title">${p.title}</h3>
      <div class="mockup-tags">
        <span class="mockup-tag">${p.category || 'Business Website'}</span>
        <span class="mockup-tag" style="color:#04AA6D; border-color:rgba(4,170,109,0.25);">Mobile First</span>
      </div>
      <p class="mockup-desc">${p.description || 'Modern, fast, mobile-friendly website designed for Sri Lankan businesses.'}</p>
      <div class="mockup-cta-link">
        <span>View Project</span>
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
      </div>
    </div>
  `;
  return card;
}

function normalizeProjectSlug(p) {
  if (!p) return '';
  // 1. If URL present, extract domain and clean path
  let urlStr = (p.url || '').trim().toLowerCase();
  if (urlStr) {
    urlStr = urlStr.replace(/^https?:\/\//, '').replace(/^www\./, '');
    urlStr = urlStr.split(/[?#]/)[0]; // strip query & hash
    urlStr = urlStr.replace(/\/+$/, ''); // strip trailing slash
    if (urlStr.length > 3) return urlStr;
  }
  // 2. Normalize title (remove parenthetical location suffix, special chars)
  const title = (p.title || '').toLowerCase()
    .replace(/\(.*?\)/g, '')
    .replace(/[^a-z0-9]/g, '')
    .trim();
  return title || (p.id || '');
}

function renderProjectsList(grid, projects){
  if (!grid) return;
  grid.innerHTML = '';
  const sorted = [...projects].sort((a, b) => {
    const aIsRescue = (a.url || '').includes('rescue24.lk');
    const bIsRescue = (b.url || '').includes('rescue24.lk');
    if (aIsRescue && !bIsRescue) return -1;
    if (!aIsRescue && bIsRescue) return 1;

    const aIsThread = (a.url || '').includes('threadandstitchlk.com');
    const bIsThread = (b.url || '').includes('threadandstitchlk.com');
    if (aIsThread && !bIsThread) return -1;
    if (!aIsThread && bIsThread) return 1;

    const aIsBizBay = (a.url || '').includes('businessbay.lk');
    const bIsBizBay = (b.url || '').includes('businessbay.lk');
    if (aIsBizBay && !bIsBizBay) return -1;
    if (!aIsBizBay && bIsBizBay) return 1;

    const aIsLotus = (a.url || '').includes('lotusceylon.com');
    const bIsLotus = (b.url || '').includes('lotusceylon.com');
    if (aIsLotus && !bIsLotus) return -1;
    if (!aIsLotus && bIsLotus) return 1;

    const aIsDanan = (a.url || '').includes('danacarbikes.com');
    const bIsDanan = (b.url || '').includes('danacarbikes.com');
    if (aIsDanan && !bIsDanan) return -1;
    if (!aIsDanan && bIsDanan) return 1;

    const aFeat = !!a.featured;
    const bFeat = !!b.featured;
    if (aFeat && !bFeat) return -1;
    if (!aFeat && bFeat) return 1;
    if (aFeat && bFeat) {
      const aOrd = (a.featuredOrder !== undefined && a.featuredOrder !== null) ? Number(a.featuredOrder) : 99;
      const bOrd = (b.featuredOrder !== undefined && b.featuredOrder !== null) ? Number(b.featuredOrder) : 99;
      if (aOrd !== bOrd) return aOrd - bOrd;
    }
    const aTime = a.createdAt?.seconds || (a._source === 'firestore' ? 9999999999 : 0);
    const bTime = b.createdAt?.seconds || (b._source === 'firestore' ? 9999999999 : 0);
    return bTime - aTime;
  });

  const pName = window.location.pathname.toLowerCase();
  const isPortfolioPage = pName.includes('portfolio') || pName.includes('projects');
  const displayList = isPortfolioPage ? sorted : sorted.slice(0, 6);

  displayList.forEach(p => {
    grid.appendChild(makeProjectCard(p));
  });
}

function getDemoProjects(){
  return [
    {
      "title": "Rescue 24 Sri Lanka",
      "category": "Vehicle Recovery & Car Carrier",
      "url": "https://rescue24.lk/",
      "image": "images/projects/rescue24.webp",
      "description": "24/7 island-wide vehicle recovery, flatbed car carrier transport, and roadside breakdown assistance across Sri Lanka with instant WhatsApp quotes.",
      "bg": "#050505",
      "featured": true,
      "featuredOrder": 1
    },
    {
      "title": "Thread & Stitch",
      "category": "Apparel & Custom Printing",
      "url": "https://threadandstitchlk.com/",
      "image": "images/projects/thread-and-stitch.webp",
      "description": "Custom T-shirt printing, sublimation apparel, polo shirts, hoodies, caps, corporate uniforms, and embroidery manufacturer in Homagama, Sri Lanka with island-wide delivery.",
      "bg": "#06142B",
      "featured": true,
      "featuredOrder": 2
    },
    {
      "title": "Business Bay Sri Lanka",
      "category": "Property Maintenance & Services",
      "url": "https://businessbay.lk/",
      "image": "images/projects/business-bay.webp",
      "description": "Home & commercial property maintenance across Colombo, Western Province, Kandy & Galle featuring 12 in-house trades, upfront LKR quotes, and 60–90 min dispatch.",
      "bg": "#06142B",
      "featured": true,
      "featuredOrder": 3
    },
    {
      "title": "Lotus Ceylon Luxury Holidays",
      "category": "Luxury Travel & Tours DMC",
      "url": "https://www.lotusceylon.com/",
      "image": "images/projects/lotus-ceylon.webp",
      "description": "Premier luxury destination management company (DMC) in Sri Lanka offering bespoke travel itineraries, wildlife safaris, cultural tours, and direct booking workflows.",
      "bg": "#16361D",
      "featured": true,
      "featuredOrder": 3
    },
    {
      "title": "Danan Car & Bike Rentals",
      "category": "Vehicle Rentals & Tourism",
      "url": "https://danacarbikes.com/",
      "image": "images/projects/danacarbikes.webp",
      "description": "Premier car, scooter & van rental platform in Kandy & Peradeniya with verified fleet showcase, AA Ceylon tourist permits, and direct WhatsApp booking.",
      "bg": "#0f172a",
      "featured": true,
      "featuredOrder": 4
    },
    {
      "title": "Zap Ceylon",
      "category": "Conglomerate & Global Trade",
      "url": "https://kanchu12345.github.io/ZAP-CEYLON-/",
      "image": "images/projects/zap-ceylon.webp",
      "description": "Premier diversified Sri Lankan conglomerate portal spanning global trade, Ceylon gems & spices, construction, finance, and digital innovation.",
      "bg": "#0f172a",
      "featured": true,
      "featuredOrder": 2
    },
    {
      "title": "Hiri Surf School (Hiriketiya)",
      "category": "Tourism & Beach Academy",
      "url": "https://hirisurfschool.com/",
      "image": "images/projects/hiri-surf-school.webp",
      "description": "Premier surf school and tropical resort booking platform in Hiriketiya, Sri Lanka with custom booking workflows.",
      "bg": "#0284c7",
      "featured": true,
      "featuredOrder": 2
    },
    {
      "title": "VeloCharts",
      "category": "FinTech & Market Analytics",
      "url": "https://velocharts.com/?v=2",
      "image": "images/projects/velocharts.webp",
      "description": "Next-generation financial market charting platform, real-time crypto & stock analytics, and automated trading algorithms.",
      "bg": "#042f2e",
      "featured": true,
      "featuredOrder": 3
    },
    {
      "title": "Hela Invest",
      "category": "Finance & Investment Advisory",
      "url": "https://helainvest.com/",
      "image": "images/projects/hela-invest.webp",
      "description": "Premier Sri Lankan investment advisory portal, wealth growth management, and financial project funding platform.",
      "bg": "#1e1b4b",
      "featured": true,
      "featuredOrder": 4
    },
    {
      "title": "Tourio LK",
      "category": "Travel & Destination Booking",
      "url": "https://tourio.lk/",
      "image": "images/projects/tourio-lk.webp",
      "description": "Comprehensive Sri Lanka travel booking platform, custom vacation packages, hotel stays, and curated adventure tours.",
      "bg": "#042f2e",
      "featured": true,
      "featuredOrder": 5
    },
    {
      "title": "Many To One AMS",
      "category": "Corporate Association Platform",
      "url": "https://manytooneams.com/",
      "image": "images/projects/many-to-one-ams.webp",
      "description": "Enterprise Association Management Software (AMS) platform engineered for non-profit organizations and member institutions.",
      "bg": "#0f172a",
      "featured": true,
      "featuredOrder": 6
    },
    {
      "title": "Shanthi Weda Madhura",
      "category": "Ayurveda & Luxury Wellness",
      "url": "https://shanthiwedamadura.com",
      "image": "images/projects/shanthi-weda-madhura.webp",
      "description": "Traditional Sri Lankan Ayurvedic hospital, medicinal wellness retreats, and international patient booking.",
      "bg": "#064e3b"
    },
    {
      "title": "Versells Lanka",
      "category": "Corporate Web App",
      "url": "https://versellslanka.com",
      "image": "images/projects/versells-lanka.webp",
      "description": "Enterprise agricultural technology & electric fencing engineering portal with interactive quote generator.",
      "bg": "#0b1329"
    },
    {
      "title": "Perx Lanka",
      "category": "Corporate & Engineering Solutions",
      "url": "http://perxlanka.com/",
      "image": "images/projects/perx-lanka.webp",
      "description": "Specialized industrial engineering, equipment supply, and corporate enterprise solutions in Sri Lanka.",
      "bg": "#1e3a8a"
    },
    {
      "title": "Lanka Sunrays",
      "category": "E-commerce & Export",
      "url": "https://lankasunrays.lk",
      "image": "images/projects/lanka-sunrays.webp",
      "description": "Solar water pumping solutions & solar engineering store with PayHere checkout and export catalog.",
      "bg": "#1c1917"
    },
    {
      "title": "Centennial Leo Club",
      "category": "Non-Profit Community",
      "url": "https://kanchu12345.github.io/richman/",
      "image": "images/projects/richmond-leos.webp",
      "description": "Official community platform for youth leadership, projects, and district news for Richmond College Leos.",
      "bg": "#172554"
    },
    {
      "title": "Nations Trust Holdings",
      "category": "Finance & UK Investment",
      "url": "https://nationstrustholdingslondon.com",
      "image": "images/projects/nations-trust-holdings.webp",
      "description": "Global migration consultancy, UK wealth management, and overseas education advisory portal.",
      "bg": "#1e1b4b"
    },
    {
      "title": "Enlyt Partners",
      "category": "Strategic Consulting",
      "url": "https://enlytpartners.com",
      "image": "images/projects/enlyt-partners.webp",
      "description": "Executive leadership consulting, organizational excellence, and business transformation architecture.",
      "bg": "#0f172a"
    },
    {
      "title": "GPS Lanka Travels",
      "category": "Travel & Tourism",
      "url": "https://gpslankatravels.com",
      "image": "images/projects/gps-lanka-travels.webp",
      "description": "Bespoke Sri Lanka island tours, wildlife safari itineraries, and instant private chauffeur booking.",
      "bg": "#042f2e"
    },
    {
      "title": "Tropica Flavours",
      "category": "FMCG & Brand",
      "url": "https://tropicaflavours.com",
      "image": "images/projects/tropica-flavours.webp",
      "description": "Pure Ceylon spice exports, certified organic vanilla, and worldwide wholesale distributor network.",
      "bg": "#312e81"
    },
    {
      "title": "DD Lanka Tours",
      "category": "Destination Travel",
      "url": "https://ddlankatours.lk/",
      "image": "images/projects/dd-lanka-tours.webp",
      "description": "Cultural heritage round-tours, luxury hotel reservations, and custom Sri Lanka vacation packages.",
      "bg": "#14532d"
    },
    {
      "title": "VITES Secure Auth 2026",
      "category": "Cybersecurity Web App",
      "url": "https://kanchu12345.github.io/VITES/vites-secure-auth-2026.html",
      "image": "images/projects/vites-secure-auth-2026.webp",
      "description": "Advanced cryptographic biometric and OTP authentication portal with 256-bit security.",
      "bg": "#1e293b"
    },
    {
      "title": "VITES Cloud Platform",
      "category": "Cloud Infrastructure",
      "url": "https://kanchu12345.github.io/VITES/",
      "image": "images/projects/vites-cloud-platform.webp",
      "description": "High-availability cloud computing and microservices management console.",
      "bg": "#0f172a"
    }
  ];
}

/* ── Load projects from Firebase & Baseline JSON (Single Source of Truth) ────── */
async function loadProjects(){
  const grids = document.querySelectorAll('#projGrid, #featuredProjectsGrid');
  if (grids.length === 0) return;
  const prefix = rootPath();

  let fbProjects = [];
  let jsonProjects = [];
  let localProjects = [];

  // 1. Fetch from Firestore (3s timeout)
  try {
    const timeoutPromise = new Promise((_, reject) => setTimeout(() => reject(new Error('timeout')), 3000));
    const fetchPromise = (async () => {
      const { db, collection, getDocs } = await import(prefix + 'js/firebase-config.js');
      return await getDocs(collection(db, 'projects'));
    })();
    const snap = await Promise.race([fetchPromise, timeoutPromise]);
    if (snap && !snap.empty) {
      snap.forEach(function(d){
        fbProjects.push({ id: d.id, ...d.data(), _source: 'firestore' });
      });
    }
  } catch(e){
    console.warn('Projects firestore notice:', e.message);
  }

  // 2. Fetch baseline data/projects.json
  try {
    const res = await fetch(prefix + 'data/projects.json?v=' + Date.now());
    const data = await res.json();
    if (Array.isArray(data) && data.length > 0) {
      jsonProjects = data.map((p, i) => ({ id: 'json_' + i, ...p, _source: 'json' }));
    }
  } catch(e){
    jsonProjects = getDemoProjects().map((p, i) => ({ id: 'demo_' + i, ...p, _source: 'json' }));
  }

  // 3. Check localStorage for any offline admin saved projects
  try {
    localProjects = JSON.parse(localStorage.getItem('infinite_custom_projects') || '[]');
  } catch(e){}

  // Combine: Firestore first (takes precedence), then local, then baseline JSON
  const merged = [...fbProjects, ...localProjects, ...jsonProjects];
  const seen = new Set();
  const unique = [];

  merged.forEach(p => {
    const slug = normalizeProjectSlug(p);
    if (slug && !seen.has(slug)) {
      seen.add(slug);
      unique.push(p);
    }
  });

  grids.forEach(grid => {
    const isFeaturedOnly = grid.id === 'featuredProjectsGrid' || (!window.location.pathname.includes('portfolio') && !window.location.pathname.includes('projects'));
    const sorted = [...unique].sort((a, b) => {
      const aIsRescue = (a.url || '').includes('rescue24.lk');
      const bIsRescue = (b.url || '').includes('rescue24.lk');
      if (aIsRescue && !bIsRescue) return -1;
      if (!aIsRescue && bIsRescue) return 1;

      const aIsThread = (a.url || '').includes('threadandstitchlk.com');
      const bIsThread = (b.url || '').includes('threadandstitchlk.com');
      if (aIsThread && !bIsThread) return -1;
      if (!aIsThread && bIsThread) return 1;

      const aIsBizBay = (a.url || '').includes('businessbay.lk');
      const bIsBizBay = (b.url || '').includes('businessbay.lk');
      if (aIsBizBay && !bIsBizBay) return -1;
      if (!aIsBizBay && bIsBizBay) return 1;

      const aIsLotus = (a.url || '').includes('lotusceylon.com');
      const bIsLotus = (b.url || '').includes('lotusceylon.com');
      if (aIsLotus && !bIsLotus) return -1;
      if (!aIsLotus && bIsLotus) return 1;

      const aIsDanan = (a.url || '').includes('danacarbikes.com');
      const bIsDanan = (b.url || '').includes('danacarbikes.com');
      if (aIsDanan && !bIsDanan) return -1;
      if (!aIsDanan && bIsDanan) return 1;

      const aFeat = !!a.featured;
      const bFeat = !!b.featured;
      if (aFeat && !bFeat) return -1;
      if (!aFeat && bFeat) return 1;
      if (aFeat && bFeat) {
        const aOrd = (a.featuredOrder !== undefined && a.featuredOrder !== null) ? Number(a.featuredOrder) : 99;
        const bOrd = (b.featuredOrder !== undefined && b.featuredOrder !== null) ? Number(b.featuredOrder) : 99;
        if (aOrd !== bOrd) return aOrd - bOrd;
      }
      const aTime = a.createdAt?.seconds || (a._source === 'firestore' ? 9999999999 : 0);
      const bTime = b.createdAt?.seconds || (b._source === 'firestore' ? 9999999999 : 0);
      return bTime - aTime;
    });
    const toRender = isFeaturedOnly ? sorted.slice(0, 6) : sorted;
    renderProjectsList(grid, toRender);
  });
}

/* ── Blog System: Reads from data/blogs.json (auto-updated by GitHub Actions) */

// Cache blogs.json for the session
let _blogsCache = null;

/* Helper: get relative path to root */
function rootPath() {
  const p = window.location.pathname;
  if (p.includes('/admin/')) return '../';
  // If in clean URL subdirectory (/projects/, /blogs/, /tutorials/, etc.)
  const parts = p.split('/').filter(Boolean);
  if (parts.length > 0 && !parts[parts.length - 1].includes('.')) {
    return '../';
  }
  return '';
}

async function getBlogsData() {
  if (_blogsCache) return _blogsCache;
  const prefix = rootPath();

  // 1. Try Firestore blogs collection with 3s timeout
  try {
    const timeoutPromise = new Promise((_, reject) => setTimeout(() => reject(new Error('timeout')), 3000));
    const fetchPromise = (async () => {
      const {db, collection, getDocs}=await import(prefix + 'js/firebase-config.js');
      const snap = await getDocs(collection(db, 'blogs'));
      if (snap && !snap.empty) {
        const articles = [];
        snap.forEach(d => {
          const item = { id: d.id, ...d.data() };
          if (item.status !== 'draft') {
            articles.push(item);
          }
        });
        return { articles };
      }
      return null;
    })();
    const fsData = await Promise.race([fetchPromise, timeoutPromise]);
    if (fsData && fsData.articles && fsData.articles.length > 0) {
      _blogsCache = fsData;
      return _blogsCache;
    }
  } catch(err) {
    // Firestore timed out or errored, fallback to JSON
  }

  // 2. Fetch data/blogs.json with 3s timeout
  try {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 3000);
    const res = await fetch(prefix + 'data/blogs.json?v=' + Date.now(), { signal: controller.signal });
    clearTimeout(timeoutId);
    if (!res.ok) throw new Error('blogs.json not available');
    const rawData = await res.json();
    const rawArticles = rawData.articles || (Array.isArray(rawData) ? rawData : []);
    const publicArticles = rawArticles.filter(a => a.status !== 'draft');
    _blogsCache = { ...rawData, articles: publicArticles };
    return _blogsCache;
  } catch(e) {
    // 3. Guaranteed hardcoded fallback (never infinite loading)
    return {
      articles: [
        { id:'fb1', title:'The Future of Corporate Web Design in 2026', category:'Web Design', date:'May 2026', description:'Explore the latest trends in enterprise web development, focusing on performance, glassmorphism, and user experience.', image:'images/blog_1.webp', body_html:'<p style="font-size:18px;line-height:1.8;color:rgba(255,255,255,0.8);">In 2026, enterprise web design is all about performance-first glassmorphism, AI-driven personalization, and immersive motion design. Infinite Creative Web Design leads the way in delivering these cutting-edge experiences to clients across Sri Lanka and internationally.</p>' },
        { id:'fb2', title:'How to Rebrand Without Losing Your Audience', category:'Brand Strategy', date:'Apr 2026', description:'A step-by-step guide to launching a new brand identity while maintaining customer loyalty and trust.', image:'images/blog_2.webp', body_html:'<p style="font-size:18px;line-height:1.8;color:rgba(255,255,255,0.8);">Rebranding is one of the most high-stakes moves a company can make. Our 5-step framework — audit, define values, test, communicate, and phase rollout — has helped over 40 international brands rebrand successfully without losing a single loyal client.</p>' },
        { id:'fb3', title:'Why We Choose Laravel for Enterprise Apps', category:'Technology', date:'Mar 2026', description:'Discover the security, scalability, and performance benefits of using Laravel for large-scale enterprise applications.', image:'images/blog_3.webp', body_html:'<p style="font-size:18px;line-height:1.8;color:rgba(255,255,255,0.8);">Laravel stands out for enterprise projects due to its built-in security (CSRF, XSS, SQL injection protection), Eloquent ORM, robust queue system, and Sanctum API authentication. At Infinite Creative Web Design, it is our framework of choice for all enterprise-grade backends.</p>' }
      ]
    };
  }
}

/* Helper: get relative path to article.html or custom article url */
function articlePath(item) {
  if (typeof item === 'object' && item !== null) {
    if (item.url) {
      if (item.url.startsWith('http://') || item.url.startsWith('https://')) return item.url;
      return rootPath() + item.url.replace(/^\.?\//, '');
    }
    return rootPath() + 'article.html?id=' + (item.id || '');
  }
  return rootPath() + 'article.html?id=' + item;
}

async function loadBlogs() {
  const grid = document.getElementById('blogGrid');
  if (!grid) return;
  grid.innerHTML = '<div style="color:rgba(255,255,255,0.4);text-align:center;padding:40px;grid-column:1/-1;">Loading articles...</div>';
  try {
    const data = await getBlogsData();
    const articles = (data.articles || []).slice(0, 6);
    if (articles.length === 0) throw new Error('empty');
    renderBlogs(articles.map(a => ({...a, url: articlePath(a)})), grid);
  } catch(e) {
    grid.innerHTML = '<div style="color:rgba(255,255,255,0.4);text-align:center;padding:40px;grid-column:1/-1;">Articles loading soon...</div>';
  }
}

async function loadAllBlogs() {
  const container = document.getElementById('blogGridAll');
  if (!container) return;
  container.innerHTML = '<div class="blog-loading-msg">Loading articles...</div>';
  
  try {
    const data = await getBlogsData();
    const articles = data.articles || [];
    if (articles.length === 0) throw new Error('empty');

    // Group articles by category
    const categorized = {};
    articles.forEach(a => {
      const cat = a.category || 'Uncategorized';
      if (!categorized[cat]) categorized[cat] = [];
      categorized[cat].push({...a, url: articlePath(a)});
    });

    const filterBar = document.getElementById('topicFilterBar');
    if (filterBar) {
      filterBar.innerHTML = '';
      
      const allBtn = document.createElement('button');
      allBtn.className = 'topic-filter-btn active';
      allBtn.textContent = 'All Topics';
      allBtn.onclick = () => filterTopics('All Topics');
      filterBar.appendChild(allBtn);

      for (const cat in categorized) {
        const btn = document.createElement('button');
        btn.className = 'topic-filter-btn';
        btn.textContent = cat;
        btn.onclick = () => filterTopics(cat);
        filterBar.appendChild(btn);
      }
    }

    function filterTopics(selectedCat) {
      if (filterBar) {
        Array.from(filterBar.children).forEach(btn => {
          if (btn.textContent === selectedCat) {
            btn.classList.add('active');
          } else {
            btn.classList.remove('active');
          }
        });
      }
      Array.from(container.children).forEach(block => {
        if (selectedCat === 'All Topics' || block.dataset.category === selectedCat) {
          block.style.display = 'block';
        } else {
          block.style.display = 'none';
        }
      });
    }

    // Remove the global grid class from the main wrapper to stack categories vertically
    container.className = '';
    container.innerHTML = '';

    const themeColors = ['#04AA6D', '#f39c12', '#9b59b6', '#e74c3c', '#3498db', '#1abc9c', '#e67e22', '#FAD0C4'];
    let colorIndex = 0;

    for (const cat in categorized) {
      const catBlock = document.createElement('div');
      catBlock.className = 'blog-category-block';
      catBlock.dataset.category = cat;

      const catHeader = document.createElement('h2');
      catHeader.className = 'blog-category-header';
      catHeader.textContent = cat;
      
      const themeColor = themeColors[colorIndex % themeColors.length];
      catHeader.style.borderBottomColor = themeColor;
      colorIndex++;

      const catGrid = document.createElement('div');
      catGrid.className = 'blog-grid-all';

      catBlock.appendChild(catHeader);
      catBlock.appendChild(catGrid);

      renderBlogs(categorized[cat], catGrid);
      container.appendChild(catBlock);
    }
  } catch(e) {
    container.innerHTML = '<div class="blog-loading-msg">No articles available yet. Check back soon.</div>';
    container.className = 'blog-grid-all';
  }
}

function renderBlogs(blogs, grid) {
  grid.innerHTML = '';
  blogs.forEach(b => {
    const imgSrc = b.image && b.image.startsWith('http') ? b.image : (rootPath() + b.image);
    grid.innerHTML += `
      <a href="${b.url}" class="blog-card glass-hover" style="display:flex;flex-direction:column;background:#282A35;border-radius:16px;overflow:hidden;text-decoration:none;border:1px solid rgba(255,255,255,0.05);transition:transform 0.3s,box-shadow 0.3s;" onmouseover="this.style.transform='translateY(-4px)';this.style.boxShadow='0 20px 40px rgba(0,0,0,0.4)'" onmouseout="this.style.transform='';this.style.boxShadow=''">
        <div style="height:200px;background:#1e1f26;position:relative;overflow:hidden;">
          <img src="${imgSrc}" alt="${b.title}" width="400" height="200" loading="lazy" decoding="async" style="width:100%;height:100%;object-fit:cover;" onerror="this.style.display='none'">
          <div style="position:absolute;top:12px;right:12px;background:rgba(4,170,109,0.9);color:#fff;font-size:9px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;padding:4px 10px;border-radius:20px;">${b.source || 'Curated'}</div>
        </div>
        <div style="padding:24px;flex:1;display:flex;flex-direction:column;">
          <div style="font-size:10px;color:#04AA6D;letter-spacing:0.15em;text-transform:uppercase;font-weight:700;margin-bottom:10px;">${b.category} • ${b.date}</div>
          <h3 style="font-family:var(--font-disp);font-size:18px;font-weight:700;color:#fff;margin-bottom:12px;line-height:1.4;flex:1;">${b.title}</h3>
          <p style="font-size:13px;color:rgba(255,255,255,0.6);line-height:1.6;margin-bottom:16px;">${(b.description||'').slice(0,160)}...</p>
          <div style="font-size:11px;color:#04AA6D;font-weight:600;letter-spacing:0.05em;">Read Article →</div>
        </div>
      </a>
    `;
  });
}

/* ── Native Article Reader ───────────────────────── */
async function loadArticle() {
  const container = document.getElementById('articleContent');
  if (!container) return;

  const params = new URLSearchParams(window.location.search);
  const id = params.get('id');
  if (!id) {
    container.innerHTML = '<div style="color:rgba(255,255,255,0.5);text-align:center;padding:60px;">No article specified.</div>';
    return;
  }

  container.innerHTML = '<div style="color:rgba(255,255,255,0.4);text-align:center;padding:60px;">Loading article...</div>';

  try {
    const data = await getBlogsData();
    const article = (data.articles || []).find(a => String(a.id) === String(id));

    if (!article) {
      container.innerHTML = '<div style="color:rgba(255,255,255,0.5);text-align:center;padding:60px;">Article not found or has expired (articles are auto-removed after 30 days).</div>';
      return;
    }

    document.title = article.title + ' | Infinite Creative Web Design';

    const imgSrc = article.image && article.image.startsWith('http') ? article.image : (rootPath() + article.image);

    container.innerHTML = `
      <a href="blogs.html" style="display:inline-flex;align-items:center;gap:8px;color:#04AA6D;font-size:14px;font-weight:600;text-decoration:none;margin-bottom:32px;letter-spacing:0.05em;" onmouseover="this.style.opacity='0.7'" onmouseout="this.style.opacity='1'">
        ← Back to all articles
      </a>
      <div style="margin-bottom:40px;">
        <div style="font-size:12px;color:#04AA6D;letter-spacing:0.15em;text-transform:uppercase;font-weight:700;margin-bottom:16px;">${article.category} • ${article.date} ${article.source ? '• <span style="color:var(--grey);">via ' + article.source + '</span>' : ''}</div>
        <h1 style="font-family:var(--font-disp);font-size:clamp(32px,5vw,48px);font-weight:800;color:var(--white);line-height:1.2;margin-bottom:0;letter-spacing:-0.02em;">${article.title}</h1>
      </div>
      ${article.image ? `<img src="${imgSrc}" alt="${article.title}" width="1024" height="512" loading="eager" decoding="async" fetchpriority="high" style="width:100%;max-height:500px;object-fit:cover;border-radius:16px;margin-bottom:48px;box-shadow:0 12px 30px rgba(0,0,0,0.08);" onerror="this.style.display='none'">` : ''}
      <div class="article-body">
        ${article.body_html || '<p>' + (article.description || '') + '</p>'}
      </div>
      <div style="margin-top:56px;padding-top:40px;border-top:1px solid rgba(0,0,0,0.08);display:flex;justify-content:space-between;align-items:center;flex-wrap:gap;">
        <a href="blogs.html" style="display:inline-flex;align-items:center;gap:8px;color:#04AA6D;font-size:14px;font-weight:600;text-decoration:none;" onmouseover="this.style.opacity='0.7'" onmouseout="this.style.opacity='1'">← More Articles</a>
        <a href="contact.html" style="display:inline-flex;align-items:center;gap:8px;background:#04AA6D;color:#fff;font-size:13px;font-weight:700;text-decoration:none;padding:12px 24px;border-radius:30px;letter-spacing:0.05em;box-shadow:0 8px 20px rgba(4,170,109,0.2);" onmouseover="this.style.background='#038a57'" onmouseout="this.style.background='#04AA6D'">Work With Us →</a>
      </div>
    `;
  } catch(e) {
    container.innerHTML = '<div style="color:rgba(255,255,255,0.5);text-align:center;padding:60px;">Error loading article. Please try again.</div>';
  }
}

/* ── Load About/Contact from Firebase settings ──── */
async function loadSettings(){
  try{
    const {db,doc,getDocs,collection}=await import('./firebase-config.js');
    const snap=await getDocs(collection(db,'settings'));
    snap.forEach(function(d){
      const s=d.data();
      if(s.aboutText){const el=document.getElementById('aboutText');if(el)el.innerHTML=s.aboutText;}
      if(s.address){const el=document.getElementById('contactAddress');if(el)el.innerHTML=s.address;}
      if(s.phone){const el=document.getElementById('contactPhone');if(el)el.textContent=s.phone;}
    });
  }catch(e){}
}

/* ── Packages & Pricing System ─────────────────── */
const DEFAULT_PACKAGES = [
  {
    "id": "pkg-starter",
    "name": "Starter Essential",
    "price": "Rs. 5,000/-",
    "priceNum": 5000,
    "tag": "Budget Hero",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": false,
    "popular": false,
    "description": "Best for Personal Profiles, Portfolios & Landing Pages",
    "features": [
      "3 Responsive Pages",
      "100% Mobile & Tablet Friendly",
      "Direct WhatsApp Chat Button",
      "Social Media Links Integration",
      "Click-to-Call & Google Map Embed",
      "Super Fast Loading Speed",
      "🎁 100% Free Cloud Hosting (Zero Monthly Fees)"
    ],
    "addon": "➕ Extra pages: Rs. 1,500/- per page",
    "cta": "Choose Starter 5K",
    "order": 1
  },
  {
    "id": "pkg-standard",
    "name": "Standard Business",
    "price": "Rs. 10,000/-",
    "priceNum": 10000,
    "tag": "Best Value",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": true,
    "popular": true,
    "description": "Best for Small Businesses & Service Providers",
    "features": [
      "Up to 5 Custom Pages",
      "Easy-to-use Admin Panel Access",
      "Interactive Contact / Inquiry Form",
      "Basic On-Page SEO Setup",
      "Free SSL Certificate Setup",
      "1 Month Free Technical Support",
      "🎁 100% Free Cloud Hosting (Zero Monthly Fees)"
    ],
    "addon": "➕ Extra pages: Rs. 1,500/- per page",
    "cta": "Choose Standard 10K",
    "order": 2
  },
  {
    "id": "pkg-advanced",
    "name": "Advanced Growth",
    "price": "Rs. 15,000/-",
    "priceNum": 15000,
    "tag": "Growth",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": false,
    "popular": false,
    "description": "Best for Growing Businesses & Active Lead Generation",
    "features": [
      "Up to 8 Pages with Modern UI Design",
      "Full Control Admin Dashboard",
      "Speed & Performance Optimization",
      "Meta Pixel & Event Tracking Setup",
      "Blog / News / Updates Section",
      "2 Rounds of Design Revisions",
      "2 Months Dedicated Support",
      "🚀 High-Speed Cloud Server Deployment"
    ],
    "addon": "Priority 2-Month Dedicated Support",
    "cta": "Choose Advanced 15K",
    "order": 3
  },
  {
    "id": "pkg-professional",
    "name": "Corporate Professional",
    "price": "Rs. 20,000/-",
    "priceNum": 20000,
    "tag": "Most Popular",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": true,
    "popular": true,
    "description": "Best for Established Companies & Corporate Brands",
    "features": [
      "Up to 12 Pages Premium Corporate Design",
      "Complete SEO & Google Search Console Setup",
      "Google Analytics (GA4) Integration",
      "Advanced Security & Spam Protection",
      "Lead Capture & Inquiries Database",
      "3 Months Extended Maintenance & Support",
      "🚀 High-Speed Cloud Server Deployment"
    ],
    "addon": "Complete Brand & Digital Asset Alignment",
    "cta": "Choose Professional 20K",
    "order": 4
  },
  {
    "id": "pkg-starter-01",
    "name": "Starter 01",
    "price": "Rs. 30,000/-",
    "originalPrice": "Rs. 37,500/-",
    "priceNum": 30000,
    "tag": "Promo Offer",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": false,
    "popular": false,
    "description": "High-impact single-page conversion landing page with business email.",
    "features": [
      "1-Page High Converting Landing Page",
      "1 Professional Business Email Account",
      "Mobile Responsive & Banner Animations",
      "Google Map Location Setup",
      "Direct Click-to-Call & WhatsApp Chat",
      "Free Basic SEO & Social Share Icons",
      "🚀 High-Speed Cloud Server Deployment"
    ],
    "addon": "Fast delivery in 2-3 business days",
    "cta": "Choose Starter 01",
    "order": 5
  },
  {
    "id": "pkg-starter-02",
    "name": "Starter 02",
    "price": "Rs. 35,000/-",
    "originalPrice": "Rs. 45,000/-",
    "priceNum": 35000,
    "tag": "Promo Offer",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": false,
    "popular": false,
    "description": "Clean 2-page website for growing services and portfolio showcases with business email.",
    "features": [
      "2 Pages Website Architecture",
      "1 Professional Business Email Account",
      "Header Slider & Image Carousel",
      "Mobile Chat System & Direct Calls",
      "Google Map Location & Free SSL",
      "Basic SEO & Social Icons",
      "🚀 High-Speed Cloud Server Deployment"
    ],
    "addon": "Priority 1-Month Support",
    "cta": "Choose Starter 02",
    "order": 6
  },
  {
    "id": "pkg-starter-03",
    "name": "Starter 03",
    "price": "Rs. 40,000/-",
    "originalPrice": "Rs. 50,000/-",
    "priceNum": 40000,
    "tag": "Promo Offer",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": false,
    "popular": false,
    "description": "Comprehensive 3-page business presentation with dedicated email & admin access.",
    "features": [
      "3 Pages Full Website (Home, Services, Contact)",
      "1 Professional Business Email Account",
      "Self-Manageable Admin Panel",
      "Header Slider & Hover Effects",
      "Google Map & Mobile Chat System",
      "Free Basic SEO & Speed Boost",
      "🚀 High-Speed Cloud Server Deployment",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Free Logo & Favicon Styling included",
    "cta": "Choose Starter 03",
    "order": 7,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-business-pro",
    "name": "Business Pro",
    "price": "Rs. 40,000/-",
    "priceNum": 40000,
    "tag": "Enterprise Architecture",
    "topic": "corporate",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": false,
    "popular": false,
    "description": "Best for High-Traffic Brands & Scalable Platforms",
    "features": [
      "Custom Multi-Page Web Architecture",
      "Bespoke UI/UX Design (Tailored to your brand)",
      "Core Web Vitals (90+ PageSpeed Target)",
      "High-Conversion Copy & CTA Layout",
      "Automated Cloud Backup Setup",
      "6 Months Priority SLA Support",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included"
    ],
    "addon": "6 Months Priority SLA Support & Free Minor Updates",
    "cta": "Choose Business Pro",
    "order": 8,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-starter-corp",
    "name": "Starter Corporate",
    "price": "Rs. 45,000/-",
    "originalPrice": "Rs. 57,500/-",
    "priceNum": 45000,
    "tag": "Corporate Special",
    "topic": "corporate",
    "sectionTitle": "🏢 Standard Corporate Packages",
    "sectionDesc": "Established business & company website packages with custom UI, business emails & admin control.",
    "featured": false,
    "popular": false,
    "description": "6-page corporate presentation built for modern companies, consultants and agencies.",
    "features": [
      "6 Custom Pages Included",
      "1 Professional Business Email Account",
      "Self-Manageable Admin Control Panel",
      "Header Slider & Banner Animations",
      "Contact & Quotation Request Forms",
      "Google Map Location & Free SSL",
      "Standard Google SEO Setup",
      "1 Month Free Maintenance & Support",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Add extra pages for Rs. 1,500/- per page",
    "cta": "Choose Starter Corp",
    "order": 9,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-silver-corp",
    "name": "Silver Corporate",
    "price": "Rs. 60,000/-",
    "originalPrice": "Rs. 75,000/-",
    "priceNum": 60000,
    "tag": "Most Popular",
    "topic": "corporate",
    "sectionTitle": "🏢 Standard Corporate Packages",
    "sectionDesc": "Established business & company website packages with custom UI, business emails & admin control.",
    "featured": true,
    "popular": true,
    "description": "10-page complete business website with 3 business email accounts & rich UI features.",
    "features": [
      "10 Custom Pages Included",
      "3 Professional Business Email Accounts",
      "Header Slider, Layer Slider & Parallax Effects",
      "Mobile Chat System & Direct Click-to-Call",
      "Google Map Location & QR Code Setup",
      "Full SEO & Google Search Console Setup",
      "Customer Generation Strategy Pro",
      "2 Months Free Priority Maintenance",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Dual Language Support (Sinhala + English) available",
    "cta": "Choose Silver Corp",
    "order": 10,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-gold-corp",
    "name": "Gold Enterprise Portal",
    "price": "Rs. 99,000/-",
    "originalPrice": "Rs. 125,000/-",
    "priceNum": 99000,
    "tag": "High Impact",
    "topic": "corporate",
    "sectionTitle": "🏢 Standard Corporate Packages",
    "sectionDesc": "Established business & company website packages with custom UI, business emails & admin control.",
    "featured": false,
    "popular": false,
    "description": "15-page full corporate portal with 5 business emails & advanced interactive sliders.",
    "features": [
      "15 Custom Pages Included",
      "5 Professional Business Email Accounts",
      "Multilayer Slider & Animated Image Carousel",
      "Mega Menu, Hover & Scroll Micro-Interactions",
      "Advanced Speed & Caching Layer",
      "Full Control Dynamic Admin Dashboard",
      "Meta Pixel & GA4 Analytics Setup",
      "PayHere / Online Card Gateway Ready",
      "3 Months Dedicated VIP Support",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Includes PayHere / Online Card Gateway option",
    "cta": "Choose Gold Corp",
    "order": 11,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-platinum-corp",
    "name": "Platinum Powerhouse",
    "price": "Rs. 125,000/-",
    "originalPrice": "Rs. 160,000/-",
    "priceNum": 125000,
    "tag": "Enterprise",
    "topic": "corporate",
    "sectionTitle": "🏢 Standard Corporate Packages",
    "sectionDesc": "Established business & company website packages with custom UI, business emails & admin control.",
    "featured": false,
    "popular": false,
    "description": "25-page enterprise powerhouse with 10 business emails & DDoS security shield.",
    "features": [
      "25 Custom Pages Included",
      "10 Professional Business Email Accounts",
      "Layer Slider, Mega Menu & Video Backgrounds",
      "DDoS Shield & Cyber Guard Security",
      "Full SEO & Rich Snippets Optimization",
      "Blog / News Publishing Automation",
      "Custom Admin Panel for Team Multi-Users",
      "6 Months Comprehensive Priority Support",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "VIP Account Manager Support included",
    "cta": "Choose Platinum Powerhouse",
    "order": 12,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-premium-global",
    "name": "Premium Global",
    "price": "Rs. 160,000/-",
    "originalPrice": "Rs. 200,000/-",
    "priceNum": 160000,
    "tag": "International",
    "topic": "international",
    "sectionTitle": "🌍 International & Premium Web Design Packages",
    "sectionDesc": "Built for export brands, multinational firms & global operations targeting international search markets.",
    "featured": false,
    "popular": false,
    "description": "30-page international corporate web system with licensed stock photos and SEO content writing.",
    "features": [
      "30 Custom Web Pages",
      "10 Business Email Accounts",
      "News & Blog Publishing System",
      "Envato Stock Photos with Premium License ($33 Value)",
      "SEO-Friendly Content Writing Included",
      "Mega Menu, Video Backgrounds & Parallax Effects",
      "Global Multi-Region CDN Deployment",
      "1 Year Dedicated Maintenance & Care",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Additional page: Rs. 8,000/- per page",
    "cta": "Choose Premium Global",
    "order": 13,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-premium-modern",
    "name": "Premium Modern",
    "price": "Rs. 200,000/-",
    "originalPrice": "Rs. 250,000/-",
    "priceNum": 200000,
    "tag": "Next-Gen 3D",
    "topic": "international",
    "sectionTitle": "🌍 International & Premium Web Design Packages",
    "sectionDesc": "Built for export brands, multinational firms & global operations targeting international search markets.",
    "featured": true,
    "popular": false,
    "description": "35-page flagship modern design with micro-interactions, 3D elements & premium design plugins.",
    "features": [
      "35 Custom Web Pages",
      "15 Business Email Accounts",
      "Next-Gen 3D Elements & Micro-Interactions",
      "Uses Premium Design Plugins & Libraries",
      "Envato Licensed Stock Photography",
      "AI Search Engine Optimization (AEO/GEO)",
      "SEO Content Writing Included",
      "1 Year Dedicated VIP Concierge Support",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Additional page: Rs. 8,000/- per page",
    "cta": "Choose Premium Modern",
    "order": 14,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-premium-international",
    "name": "Premium International",
    "price": "Rs. 250,000/-",
    "originalPrice": "Rs. 300,000/-",
    "priceNum": 250000,
    "tag": "Global Elite",
    "topic": "international",
    "sectionTitle": "🌍 International & Premium Web Design Packages",
    "sectionDesc": "Built for export brands, multinational firms & global operations targeting international search markets.",
    "featured": false,
    "popular": false,
    "description": "40-page global enterprise solution designed to capture international search traffic in US, UK, EU & Asia.",
    "features": [
      "40 Custom Web Pages",
      "20 Business Email Accounts",
      "Multi-Currency & Multi-Language Readiness",
      "Full Global SEO Target Configuration",
      "Licensed Stock Photography & Video Assets",
      "Enterprise Security & Cyber Shield Guard",
      "Dedicated Senior Account Manager",
      "🚀 High-Performance Edge Server Deployment",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Additional page: Rs. 8,000/- per page",
    "cta": "Choose Premium International",
    "order": 15,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-product-catalogue",
    "name": "Product Catalogue Solution",
    "price": "Rs. 180,000/-",
    "priceNum": 180000,
    "tag": "Wholesale & Trade",
    "topic": "ecommerce",
    "sectionTitle": "🛒 E-Commerce & Product Catalogue Solutions",
    "sectionDesc": "Complete online store & catalogue platforms ready for PayHere, Visa, Mastercard & Koko installment payments.",
    "featured": false,
    "popular": false,
    "description": "Showcase unlimited product categories and receive direct wholesale & retail inquiries.",
    "features": [
      "Unlimited Product Catalogue Display",
      "Direct WhatsApp & Email Quote Inquiries",
      "Category Filtering & Instant Search",
      "Admin Inventory & Product Management",
      "5 Business Email Accounts",
      "Google Merchant / Product Schema SEO",
      "🚀 High-Speed Cloud Server Deployment",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Conditions Apply",
    "cta": "Choose Product Catalogue",
    "order": 16,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-ecommerce-full",
    "name": "E-Commerce Stores",
    "price": "Start from Rs. 60,000/-",
    "priceNum": 60000,
    "tag": "Complete Store",
    "topic": "ecommerce",
    "sectionTitle": "🛒 E-Commerce & Product Catalogue Solutions",
    "sectionDesc": "Complete online store & catalogue platforms ready for PayHere, Visa, Mastercard & Koko installment payments.",
    "featured": true,
    "popular": false,
    "description": "Complete Online Store to Sell Products & Accept Payments",
    "features": [
      "Unlimited Product Categories & Listings",
      "Online Payment Gateways (PayHere / WebXPay / Stripe / COD)",
      "Shopping Cart & Customer Checkout System",
      "Instant WhatsApp / Email Order Notifications",
      "Inventory & Stock Management System",
      "Discount Vouchers & Coupons Engine",
      "Sales Analytics & Order Tracking",
      "🚀 High-Security Cloud Server with SSL & DDoS Guard"
    ],
    "addon": "Full setup with PayHere & Sri Lankan bank direct deposits",
    "cta": "Choose E-Commerce Store",
    "order": 17,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-service-email",
    "name": "Business Email Hosting",
    "price": "Rs. 5,000/year",
    "priceNum": 5000,
    "tag": "Digital Service",
    "topic": "services",
    "sectionTitle": "🛠️ Specialized Digital Services & Business Add-Ons",
    "sectionDesc": "Standalone digital solutions to upgrade your brand reputation, search rank, email & maintenance.",
    "featured": false,
    "popular": false,
    "description": "Professional @yourdomain.com business email hosting with webmail and anti-spam protection.",
    "features": [
      "Professional @yourdomain.com Email Addresses",
      "Webmail Access on Android & Mobile",
      "IMAP / POP3 / SMTP Support (Outlook & Mobile Sync)",
      "Advanced Spam & Virus Protection",
      "99.9% Server Uptime Guarantee",
      "Free Migration from Old Email Host",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Per 5 Accounts setup",
    "cta": "Get Email Hosting",
    "order": 18,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-service-seo",
    "name": "SEO & Google Dominance",
    "price": "Rs. 25,000/-",
    "priceNum": 25000,
    "tag": "Digital Service",
    "topic": "services",
    "sectionTitle": "🛠️ Specialized Digital Services & Business Add-Ons",
    "sectionDesc": "Standalone digital solutions to upgrade your brand reputation, search rank, email & maintenance.",
    "featured": true,
    "popular": true,
    "description": "Complete search engine optimization package to rank your website on Google Page #1.",
    "features": [
      "Keyword Research for Sri Lanka & Global Markets",
      "On-Page Technical SEO Audit & Fixes",
      "Google Search Console & Sitemap Submission",
      "Google Analytics 4 Tracking Setup",
      "Schema.org Rich Snippets JSON-LD",
      "Speed Optimization (90+ Core Web Vitals)",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Monthly SEO Growth Reports provided",
    "cta": "Boost Google Ranking",
    "order": 19,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-service-gmb",
    "name": "Google Business Profile & Local SEO",
    "price": "Rs. 15,000/-",
    "priceNum": 15000,
    "tag": "Digital Service",
    "topic": "services",
    "sectionTitle": "🛠️ Specialized Digital Services & Business Add-Ons",
    "sectionDesc": "Standalone digital solutions to upgrade your brand reputation, search rank, email & maintenance.",
    "featured": false,
    "popular": false,
    "description": "Claim, verify and optimize your Google Maps profile to attract nearby customers.",
    "features": [
      "Google Business Profile Claiming & Verification",
      "Google Maps Location Pin Setup",
      "Business Information & Hours Optimization",
      "5-Star Review Generation Strategy",
      "Product / Service Catalogue Upload",
      "Local Citation & NAP Consistency",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Increases local phone calls & walk-ins",
    "cta": "Setup Google Maps",
    "order": 20,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-service-maintenance",
    "name": "Website Maintenance & Care",
    "price": "Rs. 12,000/year",
    "priceNum": 12000,
    "tag": "Digital Service",
    "topic": "services",
    "sectionTitle": "🛠️ Specialized Digital Services & Business Add-Ons",
    "sectionDesc": "Standalone digital solutions to upgrade your brand reputation, search rank, email & maintenance.",
    "featured": false,
    "popular": false,
    "description": "Hassle-free annual website maintenance, updates, backups and security monitoring.",
    "features": [
      "Monthly Content Updates & Edits",
      "Automated Daily / Weekly Cloud Backups",
      "Security Scanning & Malware Protection",
      "Plugin & Core Engine Updates",
      "Uptime & Speed Monitoring",
      "Priority Technical Support",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Zero downtime guarantee",
    "cta": "Get Maintenance Care",
    "order": 21,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-service-logo",
    "name": "Brand Logo & Identity Suite",
    "price": "Rs. 10,000/-",
    "priceNum": 10000,
    "tag": "Digital Service",
    "topic": "services",
    "sectionTitle": "🛠️ Specialized Digital Services & Business Add-Ons",
    "sectionDesc": "Standalone digital solutions to upgrade your brand reputation, search rank, email & maintenance.",
    "featured": false,
    "popular": false,
    "description": "High-resolution vector logo design and brand assets for your company.",
    "features": [
      "3 Custom Logo Design Concepts",
      "High-Resolution Vector Source Files (AI, EPS, SVG, PNG)",
      "Transparent Background PNG Variations",
      "Favicon & Web Icon Suite",
      "Social Media Profile & Cover Banners",
      "Brand Color Palette & Typography Guidelines",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "100% Original Vector Artwork",
    "cta": "Get Custom Logo",
    "order": 22,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-app-basic",
    "name": "Basic Mobile App",
    "price": "Rs. 75,000/-",
    "priceNum": 75000,
    "tag": "Mobile App",
    "topic": "mobile-apps",
    "sectionTitle": "📱 Mobile App Development Packages",
    "sectionDesc": "Cross-platform Flutter mobile applications for iOS & Android play store deployment.",
    "featured": false,
    "popular": false,
    "description": "Essential mobile application for businesses, catalogs & appointment bookings.",
    "features": [
      "Cross-Platform iOS & Android App",
      "Flutter Architecture & Clean UI",
      "Push Notifications Integration",
      "WhatsApp Direct Chat & Inquiries",
      "Google Play Store & App Store Publishing Assistance",
      "💳 PayHere & Credit/Debit Card Gateway Included",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Ideal for service catalogs & customer portals.",
    "cta": "Choose Basic App",
    "order": 17.5,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-app-pro",
    "name": "Custom Enterprise App",
    "price": "Rs. 150,000/-",
    "priceNum": 150000,
    "tag": "Enterprise App",
    "topic": "mobile-apps",
    "sectionTitle": "📱 Mobile App Development Packages",
    "sectionDesc": "Cross-platform Flutter mobile applications for iOS & Android play store deployment.",
    "featured": true,
    "popular": true,
    "description": "Advanced custom mobile app for taxi booking, food delivery, e-commerce & live tracking.",
    "features": [
      "Full Taxi / Delivery / E-Commerce System",
      "Live GPS Location Tracking & Maps",
      "PayHere & Card Gateway Payment Integration",
      "Customer & Driver / Merchant Admin Panels",
      "Automated Push Notifications & Order Alerts",
      "6 Months Dedicated Mobile Maintenance Support",
      "📍 Google Maps Location & Local SEO Setup Included",
      "🗣️ Sinhala + English Dual Language Support Included"
    ],
    "addon": "Full custom backend & database included.",
    "cta": "Choose Enterprise App",
    "order": 17.8,
    "hasAdvancedAddons": true,
    "addonsList": [
      {
        "name": "⚡ 99+ PageSpeed Core Web Vitals Optimization",
        "price": 3500
      },
      {
        "name": "🔐 Advanced Cyber DDoS Shield & Firewall",
        "price": 4500
      },
      {
        "name": "🤖 WhatsApp AI Instant Lead Auto-Responder Bot",
        "price": 6000
      },
      {
        "name": "🎨 Custom Brand Logo & Stationery Vector Suite",
        "price": 5000
      }
    ]
  },
  {
    "id": "pkg-lead-landing-page",
    "name": "High-Converting 1-Page Landing Page",
    "price": "Rs. 8,000/-",
    "priceNum": 8000,
    "tag": "⚡ 24h Express",
    "topic": "low-cost",
    "sectionTitle": "💡 Low-Cost Web Design Packages",
    "sectionDesc": "High quality, affordable web solutions tailored for Sri Lankan startups, small businesses & personal sites.",
    "featured": true,
    "popular": true,
    "description": "High-impact 1-page sales funnel designed to turn Meta & TikTok ad traffic into direct WhatsApp sales leads.",
    "features": [
      "Single High-Converting Long-Form Landing Page",
      "Sticky WhatsApp Chat & Call-Now Buttons",
      "Fast Lead Capture Form with Instant Telegram / Email Alerts",
      "Hero Product Showcase & Customer Testimonials Grid",
      "Google Analytics 4 & Meta Pixel Pre-Configured",
      "⚡ Express 24 to 48 Hours Guaranteed Delivery",
      "🎁 100% Free Cloud Hosting (Zero Monthly Fees)"
    ],
    "addon": "Perfect for Facebook, Instagram & TikTok Ad Campaigns",
    "cta": "Choose Landing Page",
    "order": 2.5
  },
  {
    "id": "pkg-tourism-villa",
    "name": "Villa & Boutique Hotel Showcase",
    "price": "Rs. 25,000/-",
    "priceNum": 25000,
    "tag": "Villas & Resorts",
    "topic": "industry",
    "sectionTitle": "🏖️ Industry-Specific Solutions",
    "sectionDesc": "Tailored websites with direct WhatsApp reservations, Google Maps pins, and booking engines for Sri Lankan businesses.",
    "featured": true,
    "popular": true,
    "description": "Tailored presentation for Sri Lankan villas, guest houses, surf camps & boutique resort hotels.",
    "features": [
      "6 Custom Rooms & Experience Showcase Pages",
      "Room & Suite Photo Galleries with 360 View Support",
      "Direct WhatsApp & Instant Room Inquiry Form",
      "TripAdvisor, Booking.com & Airbnb Reviews Widget",
      "Google Maps Location Pin & Nearby Tourist Guide",
      "Dual Language Support (English + German / French / Sinhala)",
      "High-Speed CDN for Instant Overseas Tourist Browsing"
    ],
    "addon": "Includes Free High-Res Photo Optimization",
    "cta": "Choose Villa Package",
    "order": 20
  },
  {
    "id": "pkg-hotel-booking-engine",
    "name": "Hotel & Tour Booking Platform",
    "price": "Rs. 55,000/-",
    "priceNum": 55000,
    "tag": "Full Booking Engine",
    "topic": "industry",
    "sectionTitle": "🏖️ Industry-Specific Solutions",
    "sectionDesc": "Tailored websites with direct WhatsApp reservations, Google Maps pins, and booking engines for Sri Lankan businesses.",
    "featured": false,
    "popular": false,
    "description": "Complete hotel reservation system with live availability calendar, day tour packages & card payment deposits.",
    "features": [
      "Interactive Room Availability Calendar & Date Selector",
      "Day-by-Day Tour Packages & Excursions Showcase",
      "PayHere / Stripe International Credit Card Deposit Integration",
      "Automated Guest Confirmation Voucher PDF Emails",
      "Multi-Currency Display (USD, EUR, GBP, AUD, LKR)",
      "Full SEO Configuration for Overseas Travelers",
      "Self-Manageable Seasonal Rates & Room Blocks"
    ],
    "addon": "Zero commission per booking — 100% direct guest revenue",
    "cta": "Choose Hotel Platform",
    "order": 21
  },
  {
    "id": "pkg-restaurant-qr-menu",
    "name": "Restaurant QR Menu & Dine-In",
    "price": "Rs. 18,000/-",
    "priceNum": 18000,
    "tag": "Restaurants & Cafes",
    "topic": "industry",
    "sectionTitle": "🏖️ Industry-Specific Solutions",
    "sectionDesc": "Tailored websites with direct WhatsApp reservations, Google Maps pins, and booking engines for Sri Lankan businesses.",
    "featured": true,
    "popular": false,
    "description": "Touchless digital QR code menu for tables, social media ordering, food photos & live opening hours.",
    "features": [
      "Print-Ready Table QR Code Generator for Guests",
      "Categorized Food & Beverage Digital Menu with Photos",
      "Instant Price & Out-of-Stock Updates via Admin Phone",
      "Table Reservation & Private Dining Request Form",
      "Google Maps Directions, Operating Hours & Parking Info",
      "Instagram Food Photo Feed & Customer Reviews",
      "Mobile-First Layout Optimized for 4G/5G Smartphones"
    ],
    "addon": "Includes Table Tent QR Code PDF Print Artwork",
    "cta": "Choose QR Menu",
    "order": 22
  },
  {
    "id": "pkg-restaurant-delivery-cart",
    "name": "Online Food Ordering & Delivery System",
    "price": "Rs. 38,000/-",
    "priceNum": 38000,
    "tag": "Zero Commission Delivery",
    "topic": "industry",
    "sectionTitle": "🏖️ Industry-Specific Solutions",
    "sectionDesc": "Tailored websites with direct WhatsApp reservations, Google Maps pins, and booking engines for Sri Lankan businesses.",
    "featured": false,
    "popular": true,
    "description": "Stop paying 20-30% commissions to third-party delivery apps. Take direct orders on WhatsApp & Web.",
    "features": [
      "Interactive Food Ordering Cart with Add-ons (e.g. Extra Cheese)",
      "Direct WhatsApp Order Notification with Customer Delivery GPS",
      "PayHere Online Card Checkout + Cash on Delivery (COD)",
      "Custom Delivery Area Radius & Delivery Fee Rules",
      "Audio Beep Alert for Incoming Orders in Kitchen",
      "Customer Live Order Status (Preparing / On the Way)",
      "Automated WhatsApp Receipt & Order Confirmation"
    ],
    "addon": "Save thousands on UberEats/PickMe commissions every month",
    "cta": "Choose Food Ordering",
    "order": 23
  },
  {
    "id": "pkg-medical-clinic",
    "name": "Medical Clinic & Dental Practice",
    "price": "Rs. 22,000/-",
    "priceNum": 22000,
    "tag": "Doctors & Clinics",
    "topic": "industry",
    "sectionTitle": "🏖️ Industry-Specific Solutions",
    "sectionDesc": "Tailored websites with direct WhatsApp reservations, Google Maps pins, and booking engines for Sri Lankan businesses.",
    "featured": false,
    "popular": false,
    "description": "Trustworthy, clean medical presentation for private clinics, dental practices, pharmacies & specialist doctors.",
    "features": [
      "Doctor Profiles, Qualifications & Specialist Bio Pages",
      "Patient Online Appointment Booking & Timeslot Picker",
      "Automated WhatsApp & Email Appointment Confirmations",
      "Treatment Price List & Insurance Information Section",
      "Google Maps Location Pin, Parking & Emergency Numbers",
      "Patient Testimonials & Star Rating Trust Badges",
      "HIPAA-Conscious Secure Patient Inquiry System"
    ],
    "addon": "Includes Google My Business Doctor Map Verification Guide",
    "cta": "Choose Medical Clinic",
    "order": 24
  },
  {
    "id": "pkg-tuition-academy",
    "name": "Tuition & Training Academy Portal",
    "price": "Rs. 28,000/-",
    "priceNum": 28000,
    "tag": "Tuition & Education",
    "topic": "industry",
    "sectionTitle": "🏖️ Industry-Specific Solutions",
    "sectionDesc": "Tailored websites with direct WhatsApp reservations, Google Maps pins, and booking engines for Sri Lankan businesses.",
    "featured": true,
    "popular": true,
    "description": "Built specifically for Sri Lankan A/L, O/L tuition teachers, coaching institutes & vocational training academies.",
    "features": [
      "Class Timetable Schedule & Batch Announcement Board",
      "Online Student Registration & Admission Form",
      "Course Syllabus & Downloadable PDF Tutes / Past Papers",
      "PayHere Monthly Class Fee Payment & Bank Slip Uploader",
      "Private YouTube / Vimeo Lecture Video Embed Protection",
      "Direct WhatsApp Community & Telegram Group Join Links",
      "Exam Countdown Timer & Past Paper Archive"
    ],
    "addon": "Supports Sinhala, English & Tamil Content",
    "cta": "Choose Academy Portal",
    "order": 25
  },
  {
    "id": "pkg-single-product-funnel",
    "name": "1-Product Viral Sales Funnel",
    "price": "Rs. 18,000/-",
    "priceNum": 18000,
    "tag": "Viral Ads Funnel",
    "topic": "ecommerce",
    "sectionTitle": "🛒 E-Commerce & Product Catalogue Solutions",
    "sectionDesc": "Complete online store & catalogue platforms ready for PayHere, Visa, Mastercard & Koko installment payments.",
    "featured": true,
    "popular": true,
    "description": "Engineered specifically for single trending dropshipping products, cosmetics, electronics, or fashion.",
    "features": [
      "Ultra-Fast 1-Page Sticky Checkout Form",
      "PayHere Card Payment + Koko/Mintpay + Cash on Delivery (COD)",
      "Product Benefit Highlights, Before/After & Customer Video Demos",
      "Scarcity Countdown Timer & Limited Stock Warning Badges",
      "Meta Pixel & TikTok Pixel Conversion API Tracking Pre-installed",
      "Direct WhatsApp Order Option for Non-Tech Savvy Buyers",
      "⚡ 48 Hours Guaranteed Setup & Deployment"
    ],
    "addon": "Ready to run TikTok & Facebook Ads immediately",
    "cta": "Choose 1-Product Funnel",
    "order": 26
  },
  {
    "id": "pkg-multicategory-ecommerce",
    "name": "Retail Online Superstore",
    "price": "Rs. 75,000/-",
    "priceNum": 75000,
    "tag": "Complete Retail Shop",
    "topic": "ecommerce",
    "sectionTitle": "🛒 E-Commerce & Product Catalogue Solutions",
    "sectionDesc": "Complete online store & catalogue platforms ready for PayHere, Visa, Mastercard & Koko installment payments.",
    "featured": false,
    "popular": true,
    "description": "Full retail eCommerce shop with multi-level categories, stock management, promo coupons & courier integration.",
    "features": [
      "Up to 500 Products & Multi-Level Category Hierarchy",
      "Visa, Mastercard, PayHere, Genie, eZ Cash & COD Checkout",
      "Pronto / Prompt / Koombiyo Courier Tracking Ready",
      "Discount Coupon Codes, Flash Sale Banners & Buy-1-Get-1 Bundles",
      "Customer Accounts, Saved Wishlists & Order History",
      "Automated Low-Stock Alerts & Inventory PDF Reports",
      "Full Search Filter by Price, Size, Color & Brand"
    ],
    "addon": "Includes 100 Initial Products Uploaded by Our Team",
    "cta": "Choose Superstore",
    "order": 27
  },
  {
    "id": "pkg-maintenance-basic",
    "name": "Essential Website Care Retainer",
    "price": "Rs. 3,500/mo",
    "priceNum": 3500,
    "tag": "Monthly Care",
    "topic": "services",
    "sectionTitle": "🛠️ Specialized Digital Services & Business Add-Ons",
    "sectionDesc": "Monthly maintenance care, Google SEO ranking retainers, and specialized digital services.",
    "featured": false,
    "popular": true,
    "description": "Keep your website fast, 100% online, backed up, and updated every month with peace of mind.",
    "features": [
      "Weekly Automated Cloud Backups & Cloudflare Snapshots",
      "Continuous SSL Certificate & 24/7 Server Uptime Monitoring",
      "Malware & Security Vulnerability Scanning",
      "Up to 2 Content / Price / Photo Updates Every Month",
      "Monthly Health & Uptime Performance Report",
      "Priority WhatsApp Support for Urgent Requests",
      "No lock-in contract — cancel anytime"
    ],
    "addon": "Peace of mind so you never lose your website data",
    "cta": "Choose Monthly Care",
    "order": 28
  },
  {
    "id": "pkg-maintenance-growth",
    "name": "Growth SEO & Ranking Retainer",
    "price": "Rs. 8,500/mo",
    "priceNum": 8500,
    "tag": "Google SEO Growth",
    "topic": "services",
    "sectionTitle": "🛠️ Specialized Digital Services & Business Add-Ons",
    "sectionDesc": "Monthly maintenance care, Google SEO ranking retainers, and specialized digital services.",
    "featured": true,
    "popular": true,
    "description": "Continuous Google search ranking improvements, new blog articles & monthly traffic reporting.",
    "features": [
      "Monthly Google Search Console & Keyword Rank Audit",
      "2 Optimized SEO Articles Written & Published Monthly",
      "Google Business Profile & Maps Activity Optimization",
      "Core Web Vitals Speed Auditing & Image Compression",
      "Up to 5 Content / Banner / Offer Updates Every Month",
      "Competitor Search Ranking Keyword Tracking",
      "Dedicated Account Manager via WhatsApp Phone & Call"
    ],
    "addon": "Proven system to get onto Page 1 of Google in Sri Lanka",
    "cta": "Choose SEO Retainer",
    "order": 29
  },
  {
    "id": "pkg-social-bundle",
    "name": "🔥 ALL-IN-ONE Social Media Starter Kit",
    "price": "Rs. 8,500/-",
    "originalPrice": "Rs. 10,500/-",
    "priceNum": 8500,
    "tag": "Best Value Bundle",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": true,
    "popular": true,
    "description": "Complete 4-Platform Setup: Facebook + Instagram + Google Maps + WhatsApp Business (Save Rs. 2,000/-!)",
    "features": [
      "✅ 1. Facebook Official Business Page Setup",
      "✅ 2. Instagram Professional Profile & Bio Link",
      "✅ 3. Google Business Profile & Google Maps Pin Setup",
      "✅ 4. WhatsApp Business Account & Auto-Reply Setup",
      "🎨 Custom Matching Cover Banners & Profile Graphics",
      "🔗 All Social Profiles Linked to Website & WhatsApp",
      "⚡ 48-Hour Delivery with Full Admin Handover"
    ],
    "addon": "Save Rs. 2,000/- with this complete starter bundle!",
    "cta": "Order All-in-One Kit (Rs. 8,500)",
    "order": 30
  },
  {
    "id": "pkg-social-fb",
    "name": "Facebook Business Page Setup",
    "price": "Rs. 2,500/-",
    "priceNum": 2500,
    "tag": "Facebook",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": false,
    "popular": false,
    "description": "Complete Facebook Page setup engineered for credibility & customer inquiries.",
    "features": [
      "Official Facebook Business Page Creation",
      "High-Resolution Custom Cover Banner & Avatar Design",
      "Action Button (Direct WhatsApp / Call / Website Link)",
      "Automated Messenger Instant Welcome & FAQ Replies",
      "Complete Business Bio, Working Hours, Address & Categories",
      "Custom Username / Vanity URL (@YourBrand)"
    ],
    "addon": "Ready to connect directly with Meta Ads Manager.",
    "cta": "Order FB Page Setup (Rs. 2,500)",
    "order": 31
  },
  {
    "id": "pkg-social-ig",
    "name": "Instagram Business Profile Setup",
    "price": "Rs. 2,500/-",
    "priceNum": 2500,
    "tag": "Instagram",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": false,
    "popular": false,
    "description": "Aesthetic, high-converting Instagram profile setup for brands and creators.",
    "features": [
      "Professional / Creator Account Configuration",
      "SEO-Optimized Bio Copy & Clickable Contact Buttons",
      "4 Custom Story Highlight Covers Design",
      "Link-in-Bio Setup (Direct links to WhatsApp, Website & Catalog)",
      "Brand Category Tagging & Contact Information Integration",
      "Meta Accounts Center Linkage with Facebook"
    ],
    "addon": "Optimized for mobile visual appeal & direct DM inquiries.",
    "cta": "Order Instagram Setup (Rs. 2,500)",
    "order": 32
  },
  {
    "id": "pkg-social-google",
    "name": "Google Business Profile & Maps Pin",
    "price": "Rs. 3,500/-",
    "priceNum": 3500,
    "tag": "Google Maps Pin",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": true,
    "popular": true,
    "description": "Get found on Google Maps & local search when customers search in your area.",
    "features": [
      "Official Google Maps Pin Location Setup",
      "Google Business Profile Setup & Verification Assistance",
      "Business Hours, Contact Numbers & Website Links",
      "Product / Service Showcase & Category Classification",
      "High-Resolution Logo & Shopfront / Office Photo Uploads",
      "⭐ Direct 5-Star Review Collection Shortlink Setup"
    ],
    "addon": "Essential for retail shops, clinics, hotels, villas & restaurants.",
    "cta": "Order Google Maps Pin (Rs. 3,500)",
    "order": 33
  },
  {
    "id": "pkg-social-tiktok",
    "name": "TikTok for Business Profile",
    "price": "Rs. 2,500/-",
    "priceNum": 2500,
    "tag": "TikTok",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": false,
    "popular": false,
    "description": "Official TikTok Business profile for viral video marketing and gen-Z reach.",
    "features": [
      "TikTok Business Account Configuration",
      "Bio Optimization & Category Setup",
      "Clickable Website & WhatsApp Link Integration",
      "Branded Avatar & Profile Aesthetics",
      "Business Analytics & Ad Account Connectivity Guidance"
    ],
    "addon": "Perfect for retail fashion, food, travel and lifestyle brands.",
    "cta": "Order TikTok Setup (Rs. 2,500)",
    "order": 34
  },
  {
    "id": "pkg-social-yt",
    "name": "YouTube Channel & Branding Art",
    "price": "Rs. 3,500/-",
    "priceNum": 3500,
    "tag": "YouTube",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": false,
    "popular": false,
    "description": "Official YouTube Channel with custom channel art, banner & SEO settings.",
    "features": [
      "Official YouTube Channel Creation",
      "Custom Channel Header Banner (2560x1440) Graphic Design",
      "Profile Icon / Logo Formatting & Video Watermark Setup",
      "Channel About Section Copywriting with Target Keywords",
      "Social Media & Website Links Integration in Banner",
      "Upload Defaults & Playlist Category Architecture"
    ],
    "addon": "Engineered for video creators, coaches, academies & corporate brands.",
    "cta": "Order YouTube Setup (Rs. 3,500)",
    "order": 35
  },
  {
    "id": "pkg-social-linkedin",
    "name": "LinkedIn Corporate Company Page",
    "price": "Rs. 3,000/-",
    "priceNum": 3000,
    "tag": "B2B Corporate",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": false,
    "popular": false,
    "description": "Authoritative LinkedIn company page for B2B contracts, hiring & corporate trust.",
    "features": [
      "Official LinkedIn Company Page Setup & Custom Vanity URL",
      "Corporate Header Banner (1128x191) & Square Logo Formatting",
      "Company Overview & Tagline Copywriting with Industry Keywords",
      "Industry, Company Size, Organization Type & Location Setup",
      "Custom Call-to-Action Button (Visit Website / Contact Us)",
      "Admin Access Rights Transfer & Employee Linking Setup"
    ],
    "addon": "Essential for corporate agencies, IT companies, consultants & exporters.",
    "cta": "Order LinkedIn Page (Rs. 3,000)",
    "order": 36
  },
  {
    "id": "pkg-social-whatsapp",
    "name": "WhatsApp Business Pro Setup",
    "price": "Rs. 2,000/-",
    "priceNum": 2000,
    "tag": "WhatsApp Pro",
    "topic": "social-accounts",
    "sectionTitle": "📱 Social Media Account Creation & Branding",
    "sectionDesc": "Professional official account setup, custom visual branding, verified locations & automated customer reply systems across all major social networks.",
    "featured": false,
    "popular": false,
    "description": "Professional WhatsApp Business profile with catalog, instant greeting & quick replies.",
    "features": [
      "Verified WhatsApp Business Profile Configuration",
      "Business Description, Opening Hours, Address & Email Setup",
      "In-Chat Product / Service Catalog (Up to 5 Items with Photos & Prices)",
      "Automated Greeting Message for New Customers",
      "Automated Away Message for After-Hours Inquiries",
      "Up to 3 Quick Reply Shortcut Templates for Faster Responses"
    ],
    "addon": "Transforms your WhatsApp into an instant 24/7 sales tool.",
    "cta": "Order WhatsApp Setup (Rs. 2,000)",
    "order": 37
  },
  {
    "id": "pkg-boost-mini",
    "name": "Mini 3-Day Test Boost",
    "price": "Rs. 3,500/-",
    "priceNum": 3500,
    "tag": "Trial Boost",
    "topic": "marketing",
    "sectionTitle": "📢 Social Media & Meta Ads Boost Packages",
    "sectionDesc": "Targeted Meta (Facebook & Instagram) ad campaigns with 100% transparent ad spend. Rs. 2,000/- fixed management fee with verified ad budget injected into Meta.",
    "featured": false,
    "popular": false,
    "description": "Quick post test, page likes & initial brand engagement.",
    "features": [
      "💵 Real Meta Ad Spend: Rs. 1,500/- ($5 Injected into Ads)",
      "🛠️ Campaign Setup & Management Fee: Rs. 2,000/-",
      "⏱️ Campaign Duration: 3 Days Active Promotion",
      "🎯 Estimated Reach: 3,000 – 6,000 People",
      "📍 Targeting: City / Town / District Selection",
      "👥 Audience: Custom Age & Gender Demographics",
      "📊 Verified Meta Ads Manager Reach Screenshot Report"
    ],
    "addon": "Ideal for testing new products, menus or quick announcements.",
    "cta": "Order 3-Day Boost (Rs. 3,500)",
    "order": 38
  },
  {
    "id": "pkg-boost-starter",
    "name": "5-Day Starter Reach Boost",
    "price": "Rs. 5,000/-",
    "priceNum": 5000,
    "tag": "Local Reach",
    "topic": "marketing",
    "sectionTitle": "📢 Social Media & Meta Ads Boost Packages",
    "sectionDesc": "Targeted Meta (Facebook & Instagram) ad campaigns with 100% transparent ad spend. Rs. 2,000/- fixed management fee with verified ad budget injected into Meta.",
    "featured": false,
    "popular": false,
    "description": "Local business brand awareness, post engagement & direct inquiries.",
    "features": [
      "💵 Real Meta Ad Spend: Rs. 3,000/- ($10 Injected into Ads)",
      "🛠️ Campaign Setup & Management Fee: Rs. 2,000/-",
      "⏱️ Campaign Duration: 5 Days Active Promotion",
      "🎯 Estimated Reach: 7,000 – 15,000 People",
      "💬 Direct WhatsApp Click-to-Chat Button Setup",
      "📍 Location & Local Demographic Interest Targeting",
      "📊 Campaign Optimization & Performance Report"
    ],
    "addon": "Great for local retail shops, salons, restaurants & clinics.",
    "cta": "Order 5-Day Boost (Rs. 5,000)",
    "order": 39
  },
  {
    "id": "pkg-boost-growth",
    "name": "7-Day Growth & Lead Boost",
    "price": "Rs. 8,000/-",
    "priceNum": 8000,
    "tag": "⭐ Most Popular",
    "topic": "marketing",
    "sectionTitle": "📢 Social Media & Meta Ads Boost Packages",
    "sectionDesc": "Targeted Meta (Facebook & Instagram) ad campaigns with 100% transparent ad spend. Rs. 2,000/- fixed management fee with verified ad budget injected into Meta.",
    "featured": true,
    "popular": true,
    "description": "High-conversion buyer targeting for direct WhatsApp inquiries & calls.",
    "features": [
      "💵 Real Meta Ad Spend: Rs. 6,000/- ($20 Injected into Ads)",
      "🛠️ Campaign Setup & Management Fee: Rs. 2,000/-",
      "⏱️ Campaign Duration: 7 Days Continuous Promotion",
      "🎯 Estimated Reach: 18,000 – 35,000 People",
      "🎨 Custom High-Converting Ad Creative Graphic & Copy",
      "🎯 High-Intent Buyer Behavior & Interest Targeting",
      "💬 Direct WhatsApp & Messenger Lead Capture",
      "📊 Daily Ad Optimization & Mid-Campaign Tuning"
    ],
    "addon": "Most recommended package for driving real sales inquiries.",
    "cta": "Order 7-Day Boost (Rs. 8,000)",
    "order": 40
  },
  {
    "id": "pkg-boost-power",
    "name": "10-Day Power Sales Boost",
    "price": "Rs. 12,000/-",
    "priceNum": 12000,
    "tag": "High Sales Volume",
    "topic": "marketing",
    "sectionTitle": "📢 Social Media & Meta Ads Boost Packages",
    "sectionDesc": "Targeted Meta (Facebook & Instagram) ad campaigns with 100% transparent ad spend. Rs. 2,000/- fixed management fee with verified ad budget injected into Meta.",
    "featured": false,
    "popular": false,
    "description": "High-volume lead flow, website sales traffic & multi-audience scaling.",
    "features": [
      "💵 Real Meta Ad Spend: Rs. 10,000/- ($33 Injected into Ads)",
      "🛠️ Campaign Setup & Management Fee: Rs. 2,000/-",
      "⏱️ Campaign Duration: 10 Days High-Traffic Scale",
      "🎯 Estimated Reach: 40,000 – 80,000+ People",
      "🧪 A/B Split Testing (2 Ad Concepts) for Lowest Cost/Lead",
      "🛍️ Online Shoppers & High-Spending Layered Targeting",
      "🌐 Website Traffic or Direct WhatsApp Funnel Options",
      "📊 Comprehensive End-of-Campaign ROI Breakdown"
    ],
    "addon": "Engineered for e-commerce, seasonal sales & high-ticket services.",
    "cta": "Order 10-Day Boost (Rs. 12,000)",
    "order": 41
  },
  {
    "id": "pkg-boost-pro",
    "name": "14-Day Pro Business Scale Boost",
    "price": "Rs. 20,000/-",
    "priceNum": 20000,
    "tag": "Islandwide Domination",
    "topic": "marketing",
    "sectionTitle": "📢 Social Media & Meta Ads Boost Packages",
    "sectionDesc": "Targeted Meta (Facebook & Instagram) ad campaigns with 100% transparent ad spend. Rs. 2,000/- fixed management fee with verified ad budget injected into Meta.",
    "featured": true,
    "popular": true,
    "description": "Islandwide market visibility, retargeting & maximum customer leads.",
    "features": [
      "💵 Real Meta Ad Spend: Rs. 18,000/- ($60 Injected into Ads)",
      "🛠️ Campaign Setup & Management Fee: Rs. 2,000/-",
      "⏱️ Campaign Duration: 14 Days Active Domination",
      "🎯 Estimated Reach: 80,000 – 160,000+ People",
      "🔄 Meta Pixel Event Tracking & Custom Retargeting Audience",
      "🎬 Multi-Format Ads (Carousel, Feed Banner & Story Ads)",
      "🤖 Automated WhatsApp Instant Lead Qualification Bot Script",
      "📊 Weekly Performance Reports & Budget Scaling Suggestions"
    ],
    "addon": "For corporate brands, villas, hotels & established brands.",
    "cta": "Order 14-Day Boost (Rs. 20,000)",
    "order": 42
  },
  {
    "id": "pkg-boost-ultimate",
    "name": "30-Day Monthly Brand Accelerator",
    "price": "Rs. 38,000/-",
    "priceNum": 38000,
    "tag": "Continuous Month-Long",
    "topic": "marketing",
    "sectionTitle": "📢 Social Media & Meta Ads Boost Packages",
    "sectionDesc": "Targeted Meta (Facebook & Instagram) ad campaigns with 100% transparent ad spend. Rs. 2,000/- fixed management fee with verified ad budget injected into Meta.",
    "featured": false,
    "popular": false,
    "description": "30 Days continuous promotion for steady, non-stop daily customer inquiries.",
    "features": [
      "💵 Real Meta Ad Spend: Rs. 36,000/- (~Rs. 1,200/Day Ad Budget)",
      "🛠️ Monthly Campaign Management Fee: Rs. 2,000/-",
      "⏱️ Campaign Duration: 30 Days Continuous Promotion",
      "🎯 Estimated Reach: 180,000 – 350,000+ People",
      "🔄 Full Funnel: Awareness + Consideration + Retargeting",
      "🎨 4 Creative Refreshes throughout the month (Zero ad fatigue)",
      "📈 Continuous Bid Optimization for lowest cost per inquiry",
      "📊 24/7 Monitoring & Monthly Strategic Growth Review"
    ],
    "addon": "The ultimate monthly lead engine for serious businesses.",
    "cta": "Order 30-Day Boost (Rs. 38,000)",
    "order": 43
  }
];

async function loadPackages() {
  const grid = document.getElementById('packagesGrid');
  if (!grid) return;

  let pkgs = [];
  try {
    const { db, collection, getDocs } = await import('./firebase-config.js');
    const snap = await getDocs(collection(db, 'packages'));
    if (!snap.empty) {
      snap.forEach(d => pkgs.push({ id: d.id, ...d.data() }));
      pkgs.sort((a, b) => (Number(a.order) || 99) - (Number(b.order) || 99));
    }
  } catch (e) {
    console.log('Using local package data');
  }

  if (!pkgs || pkgs.length === 0) {
    const saved = localStorage.getItem('infinite_packages');
    if (saved) {
      try { pkgs = JSON.parse(saved); } catch(err) {}
    }
  }

  if (!pkgs || pkgs.length === 0) {
    try {
      const res = await fetch(rootPath() + 'data/packages.json?v=' + Date.now());
      if (res.ok) {
        pkgs = await res.json();
      }
    } catch(err) {}
  }

  if (!pkgs || pkgs.length === 0) {
    pkgs = DEFAULT_PACKAGES;
  }

  renderPackages(pkgs, grid);
}


/* ── Multi-Currency Engine (LKR <-> USD) ───────── */
window.USD_EXCHANGE_RATE = 300; // 300 LKR = 1 USD

window.getActiveCurrency = function() {
  return localStorage.getItem('infinite_currency') || 'LKR';
};

window.formatCurrency = function(lkrAmount, curr) {
  const current = curr || (window.getActiveCurrency ? window.getActiveCurrency() : 'LKR');
  const num = Number(lkrAmount) || 0;
  if (current === 'USD') {
    const usd = Math.max(1, Math.round(num / window.USD_EXCHANGE_RATE));
    return `$${usd}`;
  }
  return `Rs. ${num.toLocaleString()}/-`;
};

window.switchGlobalCurrency = function(curr) {
  localStorage.setItem('infinite_currency', curr);
  document.querySelectorAll('.currency-switch-btn').forEach(btn => {
    if (btn.getAttribute('data-curr') === curr) {
      btn.classList.add('active');
      btn.style.background = '#04AA6D';
      btn.style.color = '#ffffff';
      btn.style.fontWeight = '800';
    } else {
      btn.classList.remove('active');
      btn.style.background = 'transparent';
      btn.style.color = '#94a3b8';
      btn.style.fontWeight = '700';
    }
  });

  // 1. Update 3 hero cards on index.html
  document.querySelectorAll('[data-lkr-price]').forEach(el => {
    const lkr = parseInt(el.getAttribute('data-lkr-price'), 10);
    el.textContent = window.formatCurrency(lkr, curr);
  });

  // 2. Re-render packages grid if present
  if (document.getElementById('packagesGrid')) {
    loadPackages();
  }

  // 3. Re-calculate instant estimate on packages.html or index.html
  if (typeof calculateFullEstimate === 'function') {
    calculateFullEstimate();
  }
};

function parseBasePrice(priceStr) {
  const digits = String(priceStr).replace(/[^0-9]/g, '');
  return parseInt(digits, 10) || 5000;
}


window.filterPackageCategory = function(topicKey, btnEl) {
  if (btnEl) {
    document.querySelectorAll('.pkg-filter-pill').forEach(b => b.classList.remove('active'));
    btnEl.classList.add('active');
  }
  const headers = document.querySelectorAll('.pkg-section-header');
  const cards = document.querySelectorAll('.pkg-card');

  if (topicKey === 'all') {
    headers.forEach(h => h.style.display = '');
    cards.forEach(c => c.style.display = '');
  } else {
    headers.forEach(h => {
      const match = h.getAttribute('data-topic') === topicKey;
      h.style.display = match ? '' : 'none';
    });
    cards.forEach(c => {
      const match = c.getAttribute('data-topic') === topicKey;
      c.style.display = match ? '' : 'none';
    });
    const targetHeader = document.querySelector(`.pkg-section-header[data-topic="${topicKey}"]`);
    if (targetHeader) {
      targetHeader.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }
};

function renderPackages(list, container) {
  container.innerHTML = '';
  const activeCurr = window.getActiveCurrency();
  
  // Group packages by topics with explicit Section IDs for smooth scrolling
  const topics = [
    { key: 'low-cost', id: 'web-design-packages', title: '💡 Low-Cost & Starter Packages', desc: 'High quality, affordable web solutions starting from Rs. 5,000/- tailored for Sri Lankan startups, small shops & personal portfolios.' },
    { key: 'industry', id: 'industry-packages', title: '🏖️ Industry-Specific Solutions (Hotels, Villas, Food & Clinics)', desc: 'Bespoke systems engineered for Sri Lankan Villas, Boutique Hotels, Restaurant QR Menus, Doctors & Tuition Academies.' },
    { key: 'ecommerce', id: 'ecommerce-packages', title: '🛒 E-Commerce Stores & 1-Product Sales Funnels', desc: 'Single-product viral ad funnels and full multi-category retail online shops with PayHere, Visa, Mastercard & COD.' },
    { key: 'corporate', id: 'corporate-packages', title: '🏢 Standard Corporate & Business Portals', desc: 'Established business & company website packages with custom UI, business emails & admin control.' },
    { key: 'services', id: 'digital-services-packages', title: '🛠️ Website Care, Security & SEO Ranking Retainers', desc: 'Monthly peace-of-mind maintenance, automated cloud backups, and active Google Page 1 SEO retainers.' },
    { key: 'international', id: 'international-packages', title: '🌍 International & Export Web Portals', desc: 'Built for export brands, multinational firms & global operations targeting international search markets.' },
    { key: 'mobile-apps', id: 'mobile-apps-packages', title: '📱 Cross-Platform Mobile Applications', desc: 'Flutter mobile applications for iOS & Android app store deployment.' },
    { key: 'social-accounts', id: 'social-accounts-packages', title: '📱 Social Media Account Creation & Branding', desc: 'Official business account setup, custom visual branding, verified locations & automated customer reply systems across Facebook, Instagram, Google Maps, TikTok, YouTube & LinkedIn.' },
    { key: 'marketing', id: 'digital-marketing-packages', title: '📢 Social Media & Meta Ads Boost Packages', desc: 'Targeted Meta (Facebook & Instagram) ad campaign packages with 100% transparent ad spend. Rs. 2,000/- fixed management fee with verified ad budget injected into Meta.' }
  ];

  topics.forEach(t => {
    const items = list.filter(p => p.topic === t.key || p.category === t.key);
    if (!items || items.length === 0) return;

    const secHeader = document.createElement('div');
    secHeader.className = 'pkg-section-header reveal';
    secHeader.setAttribute('data-topic', t.key);
    secHeader.id = t.id || (t.key + '-packages');
    secHeader.style.cssText = 'grid-column: 1 / -1; margin-top: 36px; margin-bottom: 20px; text-align: left; background: #ffffff !important; padding: 20px 24px; border-radius: 14px; border: 1px solid #e2e8f0; border-left: 5px solid #04AA6D; box-shadow: 0 4px 16px rgba(0,0,0,0.04);';
    secHeader.innerHTML = `
      <h2 style="font-family:'Space Grotesk', sans-serif; font-size: 1.6rem; font-weight: 800; color: #0f172a !important; margin-bottom: 6px; display:flex; align-items:center; gap:10px;">${t.title}</h2>
      <p style="color: #475569 !important; font-size: 0.95rem; margin: 0; font-weight: 500; line-height:1.5;">${t.desc}</p>
    `;
    container.appendChild(secHeader);

    items.forEach((pkg, index) => {
      const basePrice = parseBasePrice(pkg.price);
      const formattedPrice = window.formatCurrency(basePrice, activeCurr);
      const formattedOrig = pkg.originalPrice ? window.formatCurrency(parseBasePrice(pkg.originalPrice), activeCurr) : '';

      const card = document.createElement('div');
      card.className = `pkg-card ${pkg.featured ? 'featured' : ''} reveal reveal-delay-${(index % 4) + 1}`;
      card.setAttribute('data-topic', t.key);
      card.id = `pkg_card_${pkg.id || index}`;
      
      // Sleek Compact International Standard Card Height
      card.style.cssText = 'background: #ffffff !important; border: 1px solid #e2e8f0 !important; border-radius: 16px; padding: 24px; display: flex; flex-direction: column; justify-content: space-between; position: relative; box-shadow: 0 8px 24px rgba(0,0,0,0.06); color: #0f172a !important; min-height: 380px; box-sizing: border-box;';

      const allFeats = pkg.features || [];
      const topFeats = allFeats.slice(0, 3);
      const moreFeats = allFeats.slice(3);

      const topFeatsHtml = topFeats.map(feat => `
        <li class="pkg-feature-item" style="display:flex; align-items:flex-start; gap:8px; font-size:0.88rem; color:#0f172a !important; line-height:1.4; font-weight:700; margin-bottom:8px;">
          <svg style="flex-shrink:0; margin-top:2px;" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#04AA6D" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg>
          <span>${feat}</span>
        </li>
      `).join('');

      const moreFeatsHtml = moreFeats.map(feat => `
        <li class="pkg-feature-item" style="display:flex; align-items:flex-start; gap:8px; font-size:0.85rem; color:#334155 !important; line-height:1.4; font-weight:600; margin-bottom:8px;">
          <svg style="flex-shrink:0; margin-top:2px;" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>
          <span>${feat}</span>
        </li>
      `).join('');

      const moreContainerId = `more_feats_${pkg.id || index}`;

      card.innerHTML = `
        <div>
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
            <span style="font-size:10px; font-weight:800; color:#04AA6D; background:rgba(4,170,109,0.12); padding:3px 10px; border-radius:20px; text-transform:uppercase; letter-spacing:0.05em;">${pkg.tag || 'Popular'}</span>
            ${pkg.featured ? '<span style="font-size:14px;">⭐</span>' : ''}
          </div>
          
          <h3 style="font-family:'Space Grotesk', sans-serif; font-size:1.35rem; font-weight:800; color:#0f172a !important; margin:0 0 4px;">${pkg.name}</h3>
          
          <div style="margin-bottom:12px;">
            <span style="font-size:1.6rem; font-weight:900; color:#04AA6D;">${formattedPrice}</span>
            ${formattedOrig ? `<span style="font-size:0.85rem; color:#94a3b8; text-decoration:line-through; margin-left:6px;">${formattedOrig}</span>` : ''}
          </div>

          <p style="font-size:0.82rem; color:#475569 !important; margin:0 0 14px; line-height:1.4; font-weight:500;">${pkg.description || ''}</p>

          <ul style="list-style:none; padding:0; margin:0 0 10px;">
            ${topFeatsHtml}
          </ul>

          ${moreFeats.length > 0 ? `
            <div id="${moreContainerId}" style="display:none; padding-top:8px; border-top:1px dashed #e2e8f0; margin-bottom:10px;">
              <ul style="list-style:none; padding:0; margin:0;">
                ${moreFeatsHtml}
              </ul>
            </div>
            <button onclick="togglePkgMore('${moreContainerId}', this)" style="background:none; border:none; color:#0284c7; font-weight:800; font-size:0.78rem; cursor:pointer; padding:0; margin-bottom:14px; display:inline-flex; align-items:center; gap:4px;">
              <span>See More Details</span> <span>▼</span>
            </button>
          ` : ''}
        </div>

        <div style="margin-top:auto; padding-top:12px;">
          <a href="https://wa.me/94789714912?text=${encodeURIComponent('Hello! I want to order ' + pkg.name + ' (' + formattedPrice + ')')}" target="_blank" rel="noopener" style="display:block; text-align:center; background:#04AA6D; color:#ffffff !important; font-weight:800; padding:10px 16px; border-radius:8px; text-decoration:none; box-shadow:0 4px 14px rgba(4,170,109,0.3); font-size:0.88rem;">
            ${pkg.cta || 'Choose Package'} &rarr;
          </a>
        </div>
      `;

      container.appendChild(card);
    });
  });
}

function updatePkgTotal(pkgId, basePrice, pkgName) {
  const cbs = document.querySelectorAll(`.pkg-addon-cb[data-pkg-id="${pkgId}"]:checked`);
  let addonTotal = 0;
  cbs.forEach(cb => addonTotal += parseInt(cb.dataset.price, 10));
  const total = basePrice + addonTotal;
  const disp = document.getElementById(`price_display_${pkgId}`);
  if (disp) {
    disp.textContent = 'Rs. ' + total.toLocaleString() + '/-';
  }
}

function orderPackageWhatsApp(pkgId, basePrice, pkgName) {
  const cbs = document.querySelectorAll(`.pkg-addon-cb[data-pkg-id="${pkgId}"]:checked`);
  let addonTotal = 0;
  const selectedAddons = [];
  cbs.forEach(cb => {
    const p = parseInt(cb.dataset.price, 10);
    addonTotal += p;
    selectedAddons.push(`• ${cb.dataset.name} (+Rs. ${p.toLocaleString()})`);
  });

  const total = basePrice + addonTotal;
  
  let msg = `👋 Hello Infinite Creative Web Design!\n\n`;
  msg += `📦 *Selected Package:* ${pkgName} (Base: Rs. ${basePrice.toLocaleString()}/-)\n`;
  
  if (selectedAddons.length > 0) {
    msg += `\n✨ *Selected Add-ons:*\n${selectedAddons.join('\n')}\n`;
  } else {
    msg += `\n✨ *Add-ons:* Standard Included Features\n`;
  }

  msg += `\n💰 *Total Investment:* Rs. ${total.toLocaleString()}/-\n`;
  msg += `🚀 I would like to get started with this package. Please let me know how to proceed!`;

  const waUrl = `https://wa.me/94789714912?text=${encodeURIComponent(msg)}`;
  window.open(waUrl, '_blank');
}

/* ── Init ───────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', function() {
  loadProjects();
  loadPackages();
  loadBlogs();
  loadAllBlogs();
  loadArticle();
  loadSettings();
  if (!document.querySelector('link[href*="additions.css"]')) {
    const lnk = document.createElement('link');
    lnk.rel = 'stylesheet';
    lnk.href = rootPath() + 'css/additions.css';
    document.head.appendChild(lnk);
  }
});

/* ── Footer Background Typing ───────────────────── */
(function initFooterBgTyping() {
  const footer = document.querySelector('.footer');
  if (!footer) return;
  const footerMain = footer.querySelector('.footer-main');
  if(footerMain) {
    footerMain.style.position = 'relative';
    footerMain.style.zIndex = '1';
  }
  const footerBottom = footer.querySelector('.footer-bottom');
  if(footerBottom) {
    footerBottom.style.position = 'relative';
    footerBottom.style.zIndex = '1';
  }

  let bgContainer = document.getElementById('footerCodeBgContainer');
  if(!bgContainer) {
    bgContainer = document.createElement('div');
    bgContainer.id = 'footerCodeBgContainer';
    bgContainer.style.position = 'absolute';
    bgContainer.style.inset = '0';
    bgContainer.style.opacity = '0.12';
    bgContainer.style.fontFamily = "'Courier New', monospace";
    bgContainer.style.fontSize = '13px';
    bgContainer.style.lineHeight = '1.6';
    bgContainer.style.color = '#04AA6D';
    bgContainer.style.overflow = 'hidden';
    bgContainer.style.pointerEvents = 'none';
    bgContainer.style.zIndex = '0';
    bgContainer.style.padding = '30px';
    bgContainer.style.display = 'flex';
    bgContainer.style.gap = '40px';
    
    for(let i=1; i<=3; i++) {
      let col = document.createElement('div');
      col.id = 'footerCodeBg' + i;
      col.style.flex = '1';
      col.style.whiteSpace = 'pre-wrap';
      col.style.wordBreak = 'break-word';
      bgContainer.appendChild(col);
    }
    footer.insertBefore(bgContainer, footer.firstChild);
  }

  const bgs = [
    document.getElementById('footerCodeBg1'),
    document.getElementById('footerCodeBg2'),
    document.getElementById('footerCodeBg3')
  ];
  if(!bgs[0]) return;
  
  const snippets = [
    "function initSys() {\n  console.log('Booting Infinity Engine...');\n  return loadModules();\n}",
    "const db = connect(process.env.DB_URL);\nawait db.sync();",
    "class InfiniteDesign extends CreativeAgency {\n  constructor() {\n    super({ premium: true, talent: 'top-3%' });\n  }\n}",
    "SELECT id, project_name FROM portfolio WHERE status = 'published' ORDER BY date DESC;",
    "import { useState, useEffect } from 'react';\nexport default function App() {\n  return <MainLayout />;\n}",
    "Route::get('/api/v1/projects', [ProjectController::class, 'index'])->middleware('api');",
    "if (quality >= 100) {\n  deployToProduction();\n} else {\n  refactor();\n}",
    "body {\n  margin: 0;\n  padding: 0;\n  background: #282A35;\n  font-family: var(--font-sans);\n}"
  ];
  
  function createTyper(bgEl) {
    let fullText = '';
    let idx = 0;
    let timer = null;
    
    function typeWriter() {
      // Always keep generating new code — never run out
      if (idx >= fullText.length - 100) {
        fullText += snippets[Math.floor(Math.random() * snippets.length)] + "\n\n";
      }
      
      bgEl.textContent = fullText.substring(0, idx+1) + "_";
      idx += Math.floor(Math.random() * 8) + 2; 
      
      // Scroll old lines out so text doesn't grow forever
      if (fullText.length > 2500 && idx > 2000) {
        let cutIndex = fullText.indexOf('\n\n', 250);
        if (cutIndex !== -1) {
          fullText = fullText.substring(cutIndex + 2);
          idx -= (cutIndex + 2);
        }
      }
      timer = setTimeout(typeWriter, Math.random() * 50 + 10);
    }
    
    function start() { if(!timer) typeWriter(); }
    function stop()  { clearTimeout(timer); timer = null; }
    
    // Start when footer scrolls into view, stop when it leaves, restart when it comes back
    const io = new IntersectionObserver(function(entries){
      entries[0].isIntersecting ? start() : stop();
    }, { threshold: 0.05 });
    io.observe(bgEl);
  }
  
  bgs.forEach(bg => { if(bg) createTyper(bg); });
})();

/* ── Terminal Mission Typing ────────────────────── */
(function initMissionTerminal(){
  const el = document.getElementById('missionTextEl');
  if(!el) return;
  
  const text = "> INITIALIZING CORE VISION...\n\n> Our eyes are fixed on the future, where we aim to stand as the #1 digital partner on the planet.\n> We understand that the road to being a world-first company is paved with challenges and hard work.\n> That is why we fight for excellence in every detail, ensuring our clients receive nothing but the best.\n> We combine a warrior's work ethic with a designer's soul to create truly world-class experiences.\n\n> Partner with us now, and let's ascend to the global stage together through sheer determination.";
  
  let idx = 0;
  let started = false;
  
  function typeMission() {
    if(idx < text.length) {
      el.textContent = text.substring(0, idx+1) + "█";
      idx += Math.floor(Math.random() * 3) + 1; // Type 1-3 chars for varied organic speed
      setTimeout(typeMission, Math.random() * 30 + 10);
    } else {
      el.textContent = text;
      // Blinking cursor at the end
      setInterval(() => {
        el.textContent = el.textContent.endsWith("█") ? text : text + "█";
      }, 500);
    }
  }
  
  const io = new IntersectionObserver(function(entries){
    if(entries[0].isIntersecting && !started){
      started = true;
      setTimeout(typeMission, 500); // 500ms delay before starting
      io.disconnect();
    }
  }, { threshold: 0.5 });
  io.observe(el);
})();

/* ── FAQ Accordion Toggle ───────────────────────── */
(function initFaq(){
  document.addEventListener('click', function(e){
    const btn = e.target.closest('.faq-question');
    if (!btn) return;
    const item = btn.closest('.faq-item');
    if (!item) return;
    const wasActive = item.classList.contains('active');
    
    // Close other FAQs in the same container if desired, or toggle
    const container = item.closest('.faq-wrap');
    if (container) {
      container.querySelectorAll('.faq-item').forEach(el => el.classList.remove('active'));
    }
    if (!wasActive) {
      item.classList.add('active');
    }
  });
})();



function togglePkgMore(id, btn) {
  const el = document.getElementById(id);
  if (!el) return;
  if (el.style.display === 'none' || !el.style.display) {
    el.style.display = 'block';
    btn.innerHTML = '<span>Show Less</span> <span>▲</span>';
  } else {
    el.style.display = 'none';
    btn.innerHTML = '<span>See More Details</span> <span>▼</span>';
  }
}


var _calcCurrentTotal = 13500;
// ════ PRICING CALCULATOR INTERACTIVE LOGIC (CLIENT-FRIENDLY & 0 DEFAULT) ════
const CALC_PACKAGES_DATA = {
  web: [
    { value: 5000, name: "Starter Website", desc: "3 Responsive Pages • 100% Mobile Ready", badge: "Personal", priceDisplay: "Rs. 5,000" },
    { value: 10000, name: "Standard Website ⭐", desc: "Up to 5 Pages + Admin Panel", badge: "Most Popular", priceDisplay: "Rs. 10,000" },
    { value: 15000, name: "Advanced Growth", desc: "Up to 8 Pages • Modern UI & Meta Pixel", badge: "Growth", priceDisplay: "Rs. 15,000" },
    { value: 20000, name: "Professional Corporate", desc: "Up to 12 Pages Corporate • Full SEO & GA4", badge: "Corporate", priceDisplay: "Rs. 20,000" },
    { value: 40000, name: "Business Pro 🚀", desc: "Custom Architecture • 6 Mo SLA Support", badge: "High-Traffic", priceDisplay: "Rs. 40,000" },
    { value: 60000, name: "E-Commerce Online Store 🛒", desc: "Unlimited Listings • PayHere Gateway", badge: "Store", priceDisplay: "From Rs. 60,000" }
  ],
  social: [
    { value: 8500, name: "🔥 All-in-One Social Kit", desc: "FB + IG + Google Maps + WhatsApp Pro", badge: "Best Value", priceDisplay: "Rs. 8,500" },
    { value: 2500, name: "Facebook Business Page", desc: "Page Setup, Cover Art & WhatsApp CTA", badge: "Social", priceDisplay: "Rs. 2,500" },
    { value: 2500, name: "Instagram Business Profile", desc: "Bio, Direct Links & 4 Story Highlights", badge: "Social", priceDisplay: "Rs. 2,500" },
    { value: 3500, name: "Google Maps & Business", desc: "Location Pin & Local Search Ranking", badge: "Google", priceDisplay: "Rs. 3,500" },
    { value: 2500, name: "TikTok for Business", desc: "Business Profile Setup & Bio Links", badge: "TikTok", priceDisplay: "Rs. 2,500" },
    { value: 3500, name: "YouTube Channel & Art", desc: "Channel Setup, SEO Tags & Banner Art", badge: "YouTube", priceDisplay: "Rs. 3,500" },
    { value: 3000, name: "LinkedIn Company Page", desc: "B2B Corporate Setup & Brand Banner", badge: "B2B", priceDisplay: "Rs. 3,000" },
    { value: 2000, name: "WhatsApp Business Pro", desc: "Catalog Setup, Greeting & Quick Replies", badge: "WhatsApp", priceDisplay: "Rs. 2,000" }
  ],
  boost: [
    { value: 3500, name: "Mini 3-Day Test Boost", desc: "Targeted Views & Initial Reach Test", badge: "3 Days", priceDisplay: "Rs. 3,500" },
    { value: 5000, name: "5-Day Starter Reach", desc: "Audience Location & Brand Awareness", badge: "5 Days", priceDisplay: "Rs. 5,000" },
    { value: 8000, name: "7-Day Growth & Leads ⭐", desc: "Direct WhatsApp Inquiries & Hot Leads", badge: "Top Choice", priceDisplay: "Rs. 8,000" },
    { value: 12000, name: "10-Day Power Sales", desc: "High Volume Inquiries & Product Sales", badge: "10 Days", priceDisplay: "Rs. 12,000" },
    { value: 20000, name: "14-Day Pro Scale", desc: "A/B Testing, Retargeting & Pixel Setup", badge: "14 Days", priceDisplay: "Rs. 20,000" },
    { value: 38000, name: "30-Day Monthly Accelerator", desc: "Full Month Continuous Scaling & Orders", badge: "30 Days", priceDisplay: "Rs. 38,000" }
  ],
  industry: [
    { value: 8000, name: "1-Page Express Landing Page", desc: "High-Converting Sales Funnel for Ads", badge: "Funnel", priceDisplay: "Rs. 8,000" },
    { value: 25000, name: "Villa & Resort Showcase 🏖️", desc: "Room Photos, 360 & Direct Bookings", badge: "Villa", priceDisplay: "Rs. 25,000" },
    { value: 55000, name: "Hotel Booking Platform ✈️", desc: "Room Calendar & PayHere Card Deposit", badge: "Hotel", priceDisplay: "Rs. 55,000" },
    { value: 18000, name: "Restaurant QR Photo Menu 🍕", desc: "Table QR Codes & Digital Food Menu", badge: "Restaurant", priceDisplay: "Rs. 18,000" },
    { value: 38000, name: "Food Delivery System 🛵", desc: "Online Cart & WhatsApp Delivery GPS", badge: "Delivery", priceDisplay: "Rs. 38,000" },
    { value: 22000, name: "Medical & Dental Clinic 🏥", desc: "Doctor Profiles & Patient Appointments", badge: "Medical", priceDisplay: "Rs. 22,000" },
    { value: 28000, name: "Tuition Academy Portal 🎓", desc: "Timetables, PDFs & Online Slip Uploader", badge: "Tuition", priceDisplay: "Rs. 28,000" },
    { value: 3500, name: "Monthly Website Care 🛠️", desc: "Weekly Backups, Security & 24/7 Uptime", badge: "Care", priceDisplay: "Rs. 3,500/mo" }
  ]
};

var _activeCalcCategory = 'web';
var _selectedCalcPkg = null;
var _calcAnimFrame = null;
var _calcCurrentTotal = 0;

function renderCalcCategoryCards(catKey) {
  _activeCalcCategory = catKey || 'web';
  const container = document.getElementById('calcCardsGrid');
  const selectEl = document.getElementById('calcTier');
  if (!container) return;

  const curr = (typeof window.getActiveCurrency === 'function') ? window.getActiveCurrency() : 'LKR';

  // Update active tab styling
  document.querySelectorAll('.calc-cat-tab').forEach(tab => {
    if (tab.getAttribute('data-cat') === _activeCalcCategory) {
      tab.classList.add('active');
    } else {
      tab.classList.remove('active');
    }
  });

  const items = CALC_PACKAGES_DATA[_activeCalcCategory] || [];
  let cardsHtml = '';
  let selectOptionsHtml = '<option value="0" data-name="No Package Selected">-- Or choose from dropdown (Rs. 0) --</option>';

  items.forEach((item, index) => {
    const isSelected = _selectedCalcPkg && _selectedCalcPkg.value === item.value && _selectedCalcPkg.name === item.name;
    const activeClass = isSelected ? 'active' : '';
    const checkText = isSelected ? '✓' : '';

    let formattedPrice = (typeof window.formatCurrency === 'function') ? window.formatCurrency(item.value, curr) : item.priceDisplay;
    if (item.value === 60000 && item.badge === 'Store') {
      formattedPrice = 'From ' + formattedPrice;
    } else if (item.value === 3500 && item.badge === 'Care') {
      formattedPrice = formattedPrice + '/mo';
    }

    cardsHtml += `
      <div class="calc-tier-card ${activeClass}" onclick="selectCalcCard('${_activeCalcCategory}', ${index})">
        <div class="calc-tier-card-top">
          <span class="calc-tier-card-name">${item.name}</span>
          <div class="calc-tier-card-check">${checkText}</div>
        </div>
        <div class="calc-tier-card-desc">${item.desc}</div>
        <div class="calc-tier-card-bottom">
          <span class="calc-tier-card-price">${formattedPrice}</span>
          <span class="calc-tier-badge">${item.badge}</span>
        </div>
      </div>
    `;

    const optSelected = isSelected ? 'selected' : '';
    selectOptionsHtml += `<option value="${item.value}" data-name="${item.name}" ${optSelected}>${item.name} — ${formattedPrice}</option>`;
  });

  container.innerHTML = cardsHtml;

  if (selectEl) {
    selectEl.innerHTML = selectOptionsHtml;
    if (_selectedCalcPkg) {
      selectEl.value = _selectedCalcPkg.value;
    } else {
      selectEl.value = "0";
    }
  }
}

function switchCalcCategory(catKey, btnEl) {
  renderCalcCategoryCards(catKey);
}

function selectCalcCard(catKey, index) {
  const item = CALC_PACKAGES_DATA[catKey] ? CALC_PACKAGES_DATA[catKey][index] : null;
  if (!item) return;

  if (_selectedCalcPkg && _selectedCalcPkg.value === item.value && _selectedCalcPkg.name === item.name) {
    _selectedCalcPkg = null;
  } else {
    _selectedCalcPkg = item;
  }

  renderCalcCategoryCards(catKey);
  calculateFullEstimate();
}

function onCalcSelectChange(selectEl) {
  const val = parseInt(selectEl.value, 10) || 0;
  if (val === 0) {
    _selectedCalcPkg = null;
  } else {
    const opt = selectEl.options[selectEl.selectedIndex];
    const optName = opt ? opt.getAttribute('data-name') : '';
    const allItems = [
      ...CALC_PACKAGES_DATA.web,
      ...CALC_PACKAGES_DATA.social,
      ...CALC_PACKAGES_DATA.boost,
      ...CALC_PACKAGES_DATA.industry
    ];
    const found = allItems.find(i => i.value === val && (optName ? i.name === optName : true));
    if (found) {
      _selectedCalcPkg = found;
    } else {
      _selectedCalcPkg = { value: val, name: optName || 'Selected Package', priceDisplay: 'Rs. ' + val.toLocaleString() };
    }
  }
  renderCalcCategoryCards(_activeCalcCategory);
  calculateFullEstimate();
}

function clearCalcPackage() {
  _selectedCalcPkg = null;
  renderCalcCategoryCards(_activeCalcCategory);
  calculateFullEstimate();
}

function animateTotalDisplay(target) {
  const displayEl = document.getElementById('calcTotalDisplay');
  if (!displayEl) return;

  const curr = (typeof window.getActiveCurrency === 'function') ? window.getActiveCurrency() : 'LKR';
  const fmt = (v) => (typeof window.formatCurrency === 'function' ? window.formatCurrency(v, curr) : ('Rs. ' + Number(v).toLocaleString() + '/-'));
  
  const start = _calcCurrentTotal;
  const diff = target - start;
  if (diff === 0) {
    displayEl.textContent = fmt(target);
    return;
  }

  const duration = 280;
  const startTime = performance.now();

  if (_calcAnimFrame) cancelAnimationFrame(_calcAnimFrame);

  function step(now) {
    const elapsed = now - startTime;
    const progress = Math.min(elapsed / duration, 1);
    const ease = progress * (2 - progress);
    const current = Math.round(start + diff * ease);

    displayEl.textContent = fmt(current);

    if (progress < 1) {
      _calcAnimFrame = requestAnimationFrame(step);
    } else {
      _calcCurrentTotal = target;
      displayEl.textContent = fmt(target);
    }
  }

  _calcAnimFrame = requestAnimationFrame(step);
}

function calculateFullEstimate() {
  const tierEl = document.getElementById('calcTier');
  const base = _selectedCalcPkg ? _selectedCalcPkg.value : (parseInt(tierEl?.value, 10) || 0);
  const tierName = _selectedCalcPkg ? _selectedCalcPkg.name : (tierEl?.options[tierEl?.selectedIndex]?.getAttribute('data-name') || 'No Package Selected');
  
  const extraPagesEl = document.getElementById('calcExtraPages');
  const extraPagesCount = parseInt(extraPagesEl ? extraPagesEl.value : 0, 10) || 0;
  const extraPagesTotal = extraPagesCount * 1500;

  let addonsTotal = 0;
  const selectedAddons = [];

  document.querySelectorAll('.calc-addon-card').forEach(card => {
    const cb = card.querySelector('.calc-addon-check');
    if (!cb) return;
    if (cb.checked) {
      card.classList.add('active');
      const p = parseInt(cb.dataset.price, 10) || 0;
      addonsTotal += p;
      selectedAddons.push({ name: cb.dataset.name, price: p });
    } else {
      card.classList.remove('active');
    }
  });

  const grandTotal = base + extraPagesTotal + addonsTotal;
  animateTotalDisplay(grandTotal);

  // Render Itemized Breakdown List
  const listEl = document.getElementById('calcItemizedList');
  if (listEl) {
    const curr = (typeof window.getActiveCurrency === 'function') ? window.getActiveCurrency() : 'LKR';
    const fmt = (v) => (typeof window.formatCurrency === 'function' ? window.formatCurrency(v, curr) : ('Rs. ' + Number(v).toLocaleString() + '/-'));

    if (grandTotal === 0) {
      listEl.innerHTML = `
        <div class="calc-itemized-empty">
          <strong>✨ No Package Selected (Rs. 0)</strong>
          Tap any service card above to view your instant itemized quote.
        </div>
      `;
    } else {
      let itemsHtml = '';
      if (base > 0) {
        itemsHtml += `
          <div class="calc-itemized-row">
            <span class="calc-itemized-name">📦 ${tierName}</span>
            <span class="calc-itemized-val">${fmt(base)}</span>
          </div>
        `;
      }

      if (extraPagesCount > 0) {
        itemsHtml += `
          <div class="calc-itemized-row">
            <span class="calc-itemized-name">📄 +${extraPagesCount} Extra Custom Page(s)</span>
            <span class="calc-itemized-val">+${fmt(extraPagesTotal)}</span>
          </div>
        `;
      }

      if (base > 0) {
        const isFreeHosting = base <= 10000;
        itemsHtml += `
          <div class="calc-itemized-row">
            <span class="calc-itemized-name">${isFreeHosting ? '🎁 Free Fast Cloud Hosting' : '🚀 Enterprise Cloud Infrastructure'}</span>
            <span class="calc-itemized-val free">FREE INCLUDED (Rs. 0 / $0)</span>
          </div>
        `;
      }

      selectedAddons.forEach(item => {
        itemsHtml += `
          <div class="calc-itemized-row">
            <span class="calc-itemized-name">✨ ${item.name}</span>
            <span class="calc-itemized-val">+${fmt(item.price)}</span>
          </div>
        `;
      });

      listEl.innerHTML = itemsHtml;
    }
  }

  // Dynamic Hosting Indicator Badge
  const hostingBadge = document.getElementById('calcHostingBadge');
  if (hostingBadge) {
    if (base === 0) {
      hostingBadge.innerHTML = `
        <span class="calc-hosting-icon">🎁</span>
        <div>
          <strong class="calc-hosting-title">Free Fast Cloud Hosting Included</strong>
          <span class="calc-hosting-desc">Starter & Standard website tiers include 100% free cloud edge hosting on GitHub Pages & Cloudflare with SSL. Zero monthly server fees.</span>
        </div>
      `;
    } else if (base <= 10000) {
      hostingBadge.innerHTML = `
        <span class="calc-hosting-icon">🎁</span>
        <div>
          <strong class="calc-hosting-title">100% Free Fast Cloud Hosting Included</strong>
          <span class="calc-hosting-desc">Zero monthly server fees for Starter & Standard tiers with Cloudflare CDN & SSL.</span>
        </div>
      `;
    } else {
      hostingBadge.innerHTML = `
        <span class="calc-hosting-icon">🚀</span>
        <div>
          <strong class="calc-hosting-title" style="color:#38bdf8;">Enterprise High-Performance Cloud Included</strong>
          <span class="calc-hosting-desc">High-concurrency traffic routing & zero-downtime SSD cloud infrastructure.</span>
        </div>
      `;
    }
  }
}

function dispatchFullWhatsAppQuote() {
  const tierEl = document.getElementById('calcTier');
  const base = _selectedCalcPkg ? _selectedCalcPkg.value : (parseInt(tierEl?.value, 10) || 0);
  const tierName = _selectedCalcPkg ? _selectedCalcPkg.name : (tierEl?.options[tierEl?.selectedIndex]?.getAttribute('data-name') || 'Custom Inquiry');
  
  const extraPagesEl = document.getElementById('calcExtraPages');
  const extraPagesCount = parseInt(extraPagesEl ? extraPagesEl.value : 0, 10) || 0;
  const extraPagesTotal = extraPagesCount * 1500;

  const curr = (typeof window.getActiveCurrency === 'function') ? window.getActiveCurrency() : 'LKR';
  const fmt = (v) => (typeof window.formatCurrency === 'function' ? window.formatCurrency(v, curr) : ('Rs. ' + Number(v).toLocaleString() + '/-'));

  const addons = [];
  if (extraPagesCount > 0) {
    addons.push('• +' + extraPagesCount + ' Extra Custom Pages (+' + fmt(extraPagesTotal) + ')');
  }

  let addonsTotal = 0;
  document.querySelectorAll('.calc-addon-check:checked').forEach(cb => {
    const p = parseInt(cb.dataset.price, 10) || 0;
    addonsTotal += p;
    addons.push('• ' + cb.dataset.name + ' (+' + fmt(p) + ')');
  });

  const grandTotal = base + extraPagesTotal + addonsTotal;
  const formattedGrandTotal = fmt(grandTotal);

  if (base === 0 && grandTotal === 0) {
    const waUrl = 'https://wa.me/94789714912?text=' + encodeURIComponent('👋 Hello Infinite Creative! I am exploring your packages on your website and would like to inquire about a custom quote for my project.');
    window.open(waUrl, '_blank');
    return;
  }

  let msg = '👋 Hello Infinite Creative Web Design!\n\n';
  msg += '📦 *Selected Package / Service:* ' + tierName + ' (Base: ' + fmt(base) + ')\n';
  
  if (base > 0) {
    if (base <= 10000) {
      msg += '🎁 *Cloud Hosting:* 100% Free Fast Cloud Hosting Included (Rs. 0/-)\n';
    } else {
      msg += '🚀 *Cloud Server:* Enterprise High-Speed Cloud Deployment Included\n';
    }
  }
  
  if (addons.length > 0) {
    msg += '\n✨ *Selected Power Add-ons:*\n' + addons.join('\n') + '\n';
  }

  msg += '\n💰 *Calculated Total Investment:* ' + formattedGrandTotal + (curr === 'USD' ? ' (~Rs. ' + grandTotal.toLocaleString() + '/-)' : '') + '\n';
  msg += '🚀 I would like to lock in this package quote. Please let me know how we can get started!';

  const waUrl = 'https://wa.me/94789714912?text=' + encodeURIComponent(msg);
  window.open(waUrl, '_blank');
}

// Global exports for HTML event handlers
window.switchCalcCategory = switchCalcCategory;
window.selectCalcCard = selectCalcCard;
window.onCalcSelectChange = onCalcSelectChange;
window.clearCalcPackage = clearCalcPackage;
window.calculateFullEstimate = calculateFullEstimate;
window.dispatchFullWhatsAppQuote = dispatchFullWhatsAppQuote;

document.addEventListener('DOMContentLoaded', () => {
  if (window.getActiveCurrency) {
    const savedCurr = window.getActiveCurrency();
    window.switchGlobalCurrency(savedCurr);
  }
  if (document.getElementById('calcCardsGrid')) {
    renderCalcCategoryCards('web');
  }
  if (document.getElementById('calcTier')) {
    calculateFullEstimate();
  }
  initPricingCarousel();
  initReviewsCarousel();
  initPagesCarousel();
  initFaqAccordion();
  initSmoothScroll();
  loadProjects();
  loadBlogs();
  loadAllBlogs();
  loadArticle();
  loadSettings();
});

/* ── Accessible Interactive FAQ Accordion ──────────────────────── */
function initFaqAccordion() {
  const items = document.querySelectorAll('.faq-item');
  if (!items.length) return;

  items.forEach(item => {
    const btn = item.querySelector('.faq-question-btn');
    if (!btn) return;

    btn.addEventListener('click', () => {
      const isAlreadyActive = item.classList.contains('active');

      // Close all items
      items.forEach(i => {
        i.classList.remove('active');
        const b = i.querySelector('.faq-question-btn');
        if (b) b.setAttribute('aria-expanded', 'false');
      });

      // Toggle current item
      if (!isAlreadyActive) {
        item.classList.add('active');
        btn.setAttribute('aria-expanded', 'true');
      }
    });

    // Keyboard support: Enter / Space
    btn.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        btn.click();
      }
    });
  });
}

/* ── Smooth Scroll Helper for CTAs ─────────────────────────────── */
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
      const targetId = this.getAttribute('href');
      if (targetId === '#' || !targetId.startsWith('#')) return;
      const targetEl = document.querySelector(targetId);
      if (targetEl) {
        e.preventDefault();
        const navOffset = 80;
        const targetPos = targetEl.getBoundingClientRect().top + window.pageYOffset - navOffset;
        window.scrollTo({
          top: targetPos,
          behavior: 'smooth'
        });
      }
    });
  });
}


/* ── Auto-Swapping Pricing Carousel Engine ─────────────────────── */
function initPricingCarousel() {
  const track = document.getElementById('pricingTrack');
  const viewport = document.getElementById('pricingViewport');
  const dotsContainer = document.getElementById('pricingDots');
  if (!track || !viewport) return;

  const cards = track.querySelectorAll('.package-card');
  if (!cards.length) return;

  let currentIndex = 0;
  let autoTimer = null;
  let isHovered = false;

  function getCardsPerView() {
    if (window.innerWidth <= 680) return 1;
    if (window.innerWidth <= 1024) return 2;
    return 3;
  }

  function getMaxIndex() {
    return Math.max(0, cards.length - getCardsPerView());
  }

  function renderDots() {
    if (!dotsContainer) return;
    dotsContainer.innerHTML = '';
    const totalDots = getMaxIndex() + 1;
    for (let i = 0; i < totalDots; i++) {
      const dot = document.createElement('div');
      dot.className = 'pricing-dot' + (i === currentIndex ? ' active' : '');
      dot.setAttribute('role', 'button');
      dot.setAttribute('tabindex', '0');
      dot.setAttribute('aria-label', 'Go to package ' + (i + 1));
      dot.onclick = () => {
        currentIndex = i;
        updateSlider();
        resetTimer();
      };
      dotsContainer.appendChild(dot);
    }
  }

  function updateSlider() {
    const maxIdx = getMaxIndex();
    if (currentIndex > maxIdx) currentIndex = 0;
    if (currentIndex < 0) currentIndex = maxIdx;

    const firstCard = cards[0];
    const cardWidth = firstCard.getBoundingClientRect().width;
    const gap = 24;
    const shift = currentIndex * (cardWidth + gap);

    track.style.transform = 'translateX(-' + shift + 'px)';

    if (dotsContainer) {
      const dots = dotsContainer.querySelectorAll('.pricing-dot');
      dots.forEach((d, idx) => {
        d.classList.toggle('active', idx === currentIndex);
      });
    }
  }

  window.carouselNext = function() {
    const maxIdx = getMaxIndex();
    currentIndex = (currentIndex >= maxIdx) ? 0 : currentIndex + 1;
    updateSlider();
    resetTimer();
  };

  window.carouselPrev = function() {
    const maxIdx = getMaxIndex();
    currentIndex = (currentIndex <= 0) ? maxIdx : currentIndex - 1;
    updateSlider();
    resetTimer();
  };

  window.jumpCarouselCategory = function(catKey, btnEl) {
    if (btnEl) {
      document.querySelectorAll('.pricing-tab-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
    }
    if (catKey === 'all') {
      currentIndex = 0;
    } else {
      let targetIdx = -1;
      cards.forEach((c, idx) => {
        if (targetIdx === -1 && c.getAttribute('data-category') === catKey) {
          targetIdx = idx;
        }
      });
      if (targetIdx !== -1) {
        currentIndex = Math.min(targetIdx, getMaxIndex());
      }
    }
    updateSlider();
    resetTimer();
  };

  function startTimer() {
    stopTimer();
    autoTimer = setInterval(() => {
      if (!isHovered) {
        const maxIdx = getMaxIndex();
        currentIndex = (currentIndex >= maxIdx) ? 0 : currentIndex + 1;
        updateSlider();
      }
    }, 4500);
  }

  function stopTimer() {
    if (autoTimer) {
      clearInterval(autoTimer);
      autoTimer = null;
    }
  }

  function resetTimer() {
    startTimer();
  }

  const wrapper = document.getElementById('pricingCarouselWrapper');
  if (wrapper) {
    wrapper.addEventListener('mouseenter', () => { isHovered = true; });
    wrapper.addEventListener('mouseleave', () => { isHovered = false; });
    
    // Touch swipe support for mobile
    let touchStartX = 0;
    let touchEndX = 0;
    wrapper.addEventListener('touchstart', e => {
      touchStartX = e.changedTouches[0].screenX;
      isHovered = true;
    }, { passive: true });
    wrapper.addEventListener('touchend', e => {
      touchEndX = e.changedTouches[0].screenX;
      isHovered = false;
      if (touchStartX - touchEndX > 50) {
        window.carouselNext();
      } else if (touchEndX - touchStartX > 50) {
        window.carouselPrev();
      }
    }, { passive: true });
  }

  window.addEventListener('resize', () => {
    renderDots();
    updateSlider();
  });

  renderDots();
  updateSlider();
  startTimer();
}


/* ── Auto-Swapping Pages Showcase Carousel Engine ───────────────── */
function initPagesCarousel() {
  const track = document.getElementById('pagesTrack');
  const viewport = document.getElementById('pagesViewport');
  const dotsContainer = document.getElementById('pagesDots');
  if (!track || !viewport) return;

  const cards = track.querySelectorAll('.page-showcase-card');
  if (!cards.length) return;

  let currentIndex = 0;
  let autoTimer = null;
  let isHovered = false;

  function getCardsPerView() {
    if (window.innerWidth <= 680) return 1;
    if (window.innerWidth <= 1024) return 2;
    return 3;
  }

  function getMaxIndex() {
    return Math.max(0, cards.length - getCardsPerView());
  }

  function renderDots() {
    if (!dotsContainer) return;
    dotsContainer.innerHTML = '';
    const totalDots = getMaxIndex() + 1;
    for (let i = 0; i < totalDots; i++) {
      const dot = document.createElement('div');
      dot.className = 'page-dot' + (i === currentIndex ? ' active' : '');
      dot.setAttribute('role', 'button');
      dot.setAttribute('tabindex', '0');
      dot.setAttribute('aria-label', 'Go to page card ' + (i + 1));
      dot.onclick = () => {
        currentIndex = i;
        updateSlider();
        resetTimer();
      };
      dotsContainer.appendChild(dot);
    }
  }

  function updateSlider() {
    const maxIdx = getMaxIndex();
    if (currentIndex > maxIdx) currentIndex = 0;
    if (currentIndex < 0) currentIndex = maxIdx;

    const firstCard = cards[0];
    const cardWidth = firstCard.getBoundingClientRect().width;
    const gap = 24;
    const shift = currentIndex * (cardWidth + gap);

    track.style.transform = 'translateX(-' + shift + 'px)';

    if (dotsContainer) {
      const dots = dotsContainer.querySelectorAll('.page-dot');
      dots.forEach((d, idx) => {
        d.classList.toggle('active', idx === currentIndex);
      });
    }
  }

  window.pagesCarouselNext = function() {
    const maxIdx = getMaxIndex();
    currentIndex = (currentIndex >= maxIdx) ? 0 : currentIndex + 1;
    updateSlider();
    resetTimer();
  };

  window.pagesCarouselPrev = function() {
    const maxIdx = getMaxIndex();
    currentIndex = (currentIndex <= 0) ? maxIdx : currentIndex - 1;
    updateSlider();
    resetTimer();
  };

  function startTimer() {
    stopTimer();
    autoTimer = setInterval(() => {
      if (!isHovered) {
        const maxIdx = getMaxIndex();
        currentIndex = (currentIndex >= maxIdx) ? 0 : currentIndex + 1;
        updateSlider();
      }
    }, 3800);
  }

  function stopTimer() {
    if (autoTimer) {
      clearInterval(autoTimer);
      autoTimer = null;
    }
  }

  function resetTimer() {
    startTimer();
  }

  const wrapper = document.getElementById('pagesCarouselWrapper');
  if (wrapper) {
    wrapper.addEventListener('mouseenter', () => { isHovered = true; });
    wrapper.addEventListener('mouseleave', () => { isHovered = false; });
    
    let touchStartX = 0;
    let touchEndX = 0;
    wrapper.addEventListener('touchstart', e => {
      touchStartX = e.changedTouches[0].screenX;
      isHovered = true;
    }, { passive: true });
    wrapper.addEventListener('touchend', e => {
      touchEndX = e.changedTouches[0].screenX;
      isHovered = false;
      if (touchStartX - touchEndX > 45) {
        window.pagesCarouselNext();
      } else if (touchEndX - touchStartX > 45) {
        window.pagesCarouselPrev();
      }
    }, { passive: true });
  }

  window.addEventListener('resize', () => {
    renderDots();
    updateSlider();
  });

  renderDots();
  updateSlider();
  startTimer();
}

/* ── Auto-Swapping Reviews Carousel Engine ─────────────────────── */
function initReviewsCarousel() {
  const track = document.getElementById('reviewsTrack');
  const viewport = document.getElementById('reviewsViewport');
  const dotsContainer = document.getElementById('reviewsDots');
  if (!track || !viewport) return;

  const cards = Array.from(track.children);
  if (!cards.length) return;

  let currentIndex = 0;
  let timer = null;
  let isHovered = false;

  function getVisibleCount() {
    if (window.innerWidth <= 640) return 1;
    if (window.innerWidth <= 1024) return 2;
    return 3;
  }

  function getMaxIndex() {
    const visible = getVisibleCount();
    return Math.max(0, cards.length - visible);
  }

  function renderDots() {
    if (!dotsContainer) return;
    dotsContainer.innerHTML = '';
    const maxIdx = getMaxIndex();
    for (let i = 0; i <= maxIdx; i++) {
      const dot = document.createElement('button');
      dot.className = 'carousel-dot' + (i === currentIndex ? ' active' : '');
      dot.setAttribute('aria-label', 'Go to review slide ' + (i + 1));
      dot.onclick = () => {
        currentIndex = i;
        updateSlider();
        resetTimer();
      };
      dotsContainer.appendChild(dot);
    }
  }

  function updateSlider() {
    const maxIdx = getMaxIndex();
    if (currentIndex > maxIdx) currentIndex = 0;
    if (currentIndex < 0) currentIndex = maxIdx;

    const firstCard = cards[0];
    if (!firstCard) return;

    const cardWidth = firstCard.getBoundingClientRect().width;
    const style = window.getComputedStyle(track);
    const gap = parseFloat(style.gap) || 20;
    const shift = currentIndex * (cardWidth + gap);

    track.style.transform = 'translateX(-' + shift + 'px)';

    if (dotsContainer) {
      const dots = dotsContainer.querySelectorAll('.carousel-dot');
      dots.forEach((d, idx) => {
        d.classList.toggle('active', idx === currentIndex);
      });
    }
  }

  window.reviewsCarouselNext = function() {
    const maxIdx = getMaxIndex();
    currentIndex = (currentIndex >= maxIdx) ? 0 : currentIndex + 1;
    updateSlider();
    resetTimer();
  };

  window.reviewsCarouselPrev = function() {
    const maxIdx = getMaxIndex();
    currentIndex = (currentIndex <= 0) ? maxIdx : currentIndex - 1;
    updateSlider();
    resetTimer();
  };

  function startTimer() {
    stopTimer();
    timer = setInterval(() => {
      if (!isHovered) {
        const maxIdx = getMaxIndex();
        currentIndex = (currentIndex >= maxIdx) ? 0 : currentIndex + 1;
        updateSlider();
      }
    }, 4500);
  }

  function stopTimer() {
    if (timer) clearInterval(timer);
    timer = null;
  }

  function resetTimer() {
    stopTimer();
    startTimer();
  }

  const wrapper = document.getElementById('reviewsCarouselWrapper');
  if (wrapper) {
    wrapper.addEventListener('mouseenter', () => { isHovered = true; });
    wrapper.addEventListener('mouseleave', () => { isHovered = false; });
    
    let touchStartX = 0;
    let touchEndX = 0;
    wrapper.addEventListener('touchstart', e => {
      touchStartX = e.changedTouches[0].screenX;
      isHovered = true;
    }, { passive: true });
    wrapper.addEventListener('touchend', e => {
      touchEndX = e.changedTouches[0].screenX;
      isHovered = false;
      if (touchStartX - touchEndX > 45) {
        window.reviewsCarouselNext();
      } else if (touchEndX - touchStartX > 45) {
        window.reviewsCarouselPrev();
      }
    }, { passive: true });
  }

  window.addEventListener('resize', () => {
    renderDots();
    updateSlider();
  });

  renderDots();
  updateSlider();
  startTimer();
}
