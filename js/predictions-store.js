/**
 * Shared Predictions Data Layer (Firestore + Safe Public Fallback)
 * - Public pages read ONLY status === 'published' predictions
 * - Never exposes any AI API keys on the client
 * - Published predictions are immutable in core terms; post-publish changes
 *   are recorded in the visible `corrections` array.
 */
import {
  db,
  collection,
  getDocs,
  doc,
  setDoc,
  updateDoc,
  deleteDoc,
  query,
  where,
  serverTimestamp
} from './firebase-config.js';

export const PREDICTION_CATEGORIES = [
  'Weather',
  'Climate',
  'Geopolitics',
  'Sport',
  'Wars',
  'Stock Market',
  'Currency',
  'Gold',
  'Technology & AI',
  'Space & Science',
  'Economy & Macro',
  'Crypto & Markets',
  'Cybersecurity',
  'Entertainment & Gaming',
  'Sri Lanka & World',
  'Global Threats & Hazards'
];

export const DISCLAIMER_TEXT =
  'AI-generated probability estimates based on public data and historical trends — not official meteorological, financial, legal, or military forecasts or advice. No prediction is ever 100% certain.';

export function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

export function formatDate(iso) {
  if (!iso) return '—';
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return String(iso);
  return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
}

export function daysUntil(iso) {
  if (!iso) return null;
  const now = new Date();
  const target = new Date(iso);
  if (Number.isNaN(target.getTime())) return null;
  return Math.ceil((target.getTime() - now.getTime()) / (1000 * 60 * 60 * 24));
}

export async function fetchPublishedPredictions() {
  const byId = new Map();

  // 1. Load daily auto-published predictions from static JSON (instant, zero auth/rules friction)
  try {
    const res = await fetch('data/predictions-published.json?v=' + Date.now());
    if (res.ok) {
      const json = await res.json();
      (json.predictions || []).forEach(p => {
        if (p.id && p.status === 'published') byId.set(p.id, p);
      });
    }
  } catch (_) {}

  // 2. Merge Firestore predictions & admin resolutions/corrections/rejections on top
  try {
    const q = query(collection(db, 'predictions'), where('status', '==', 'published'));
    const snap = await getDocs(q);
    snap.forEach(s => byId.set(s.id, { id: s.id, ...s.data() }));
  } catch (err) {
    console.warn('Firestore predictions merge skipped:', err?.message || err);
  }

  const results = Array.from(byId.values());
  results.sort((a, b) => String(b.publish_date || '').localeCompare(String(a.publish_date || '')));
  return results;
}

export async function fetchPublishedById(id) {
  const all = await fetchPublishedPredictions();
  return all.find(p => p.id === id) || null;
}

export async function fetchAllPredictionsAdmin() {
  const results = [];
  const snap = await getDocs(collection(db, 'predictions'));
  snap.forEach(s => results.push({ id: s.id, ...s.data() }));
  results.sort((a, b) => String(b.created_at || b.publish_date || '').localeCompare(String(a.created_at || a.publish_date || '')));
  return results;
}

export async function syncDraftsFromJsonToFirestore(existingIdsSet) {
  let imported = 0;
  const res = await fetch('../data/prediction-drafts.json?v=' + Date.now());
  if (!res.ok) return 0;
  const payload = await res.json();
  const drafts = payload.drafts || [];
  for (const d of drafts) {
    if (!d.id || d.status === 'published' || existingIdsSet.has(d.id)) continue;
    const cleanProb = Math.max(1, Math.min(99, Number(d.probability) || 50));
    await setDoc(doc(db, 'predictions', d.id), {
      title: String(d.title || '').slice(0, 220),
      category: PREDICTION_CATEGORIES.includes(d.category) ? d.category : 'Geopolitics',
      statement: String(d.statement || ''),
      probability: cleanProb,
      reasoning: String(d.reasoning || ''),
      historical_basis: String(d.historical_basis || ''),
      forecast_type: d.forecast_type === 'trend' ? 'trend' : 'daily',
      sources: Array.isArray(d.sources) ? d.sources : [],
      publish_date: d.publish_date || new Date().toISOString().slice(0, 10),
      resolution_date: d.resolution_date || '',
      status: 'draft',
      outcome: 'pending',
      corrections: [],
      created_at: d.generated_at || new Date().toISOString(),
      updated_at: serverTimestamp()
    });
    imported++;
  }
  return imported;
}

export async function saveDraftEdits(id, fields) {
  const cleanProb = Math.max(1, Math.min(99, Number(fields.probability) || 50));
  await updateDoc(doc(db, 'predictions', id), {
    title: String(fields.title || '').slice(0, 220),
    category: fields.category,
    statement: String(fields.statement || ''),
    probability: cleanProb,
    reasoning: String(fields.reasoning || ''),
    historical_basis: String(fields.historical_basis || ''),
    resolution_date: String(fields.resolution_date || ''),
    updated_at: serverTimestamp()
  });
}

export async function approveAndPublishPrediction(id) {
  const today = new Date().toISOString().slice(0, 10);
  await updateDoc(doc(db, 'predictions', id), {
    status: 'published',
    publish_date: today,
    published_at: new Date().toISOString(),
    updated_at: serverTimestamp()
  });
}

export async function rejectPrediction(id) {
  await updateDoc(doc(db, 'predictions', id), {
    status: 'rejected',
    updated_at: serverTimestamp()
  });
}

export async function resolvePrediction(id, outcome, resolutionNote = '') {
  if (!['correct', 'wrong', 'pending'].includes(outcome)) {
    throw new Error('Invalid outcome');
  }
  await updateDoc(doc(db, 'predictions', id), {
    outcome,
    resolution_note: String(resolutionNote || '').trim(),
    resolved_at: outcome === 'pending' ? '' : new Date().toISOString(),
    updated_at: serverTimestamp()
  });
}

export async function appendVisibleCorrection(id, existingCorrections, noteText) {
  const cleanNote = String(noteText || '').trim();
  if (!cleanNote) throw new Error('Correction note cannot be empty');
  const updated = [
    ...(Array.isArray(existingCorrections) ? existingCorrections : []),
    {
      timestamp: new Date().toISOString(),
      note: cleanNote
    }
  ];
  await updateDoc(doc(db, 'predictions', id), {
    corrections: updated,
    updated_at: serverTimestamp()
  });
  return updated;
}

export async function deletePredictionDoc(id) {
  await deleteDoc(doc(db, 'predictions', id));
}

export function computeTrackRecord(predictions) {
  const stats = {
    total: predictions.length,
    correct: 0,
    wrong: 0,
    pending: 0,
    resolved: 0,
    accuracyPct: null,
    byCategory: {}
  };

  for (const cat of PREDICTION_CATEGORIES) {
    stats.byCategory[cat] = { total: 0, correct: 0, wrong: 0, pending: 0, resolved: 0, accuracyPct: null };
  }

  for (const p of predictions) {
    const cat = PREDICTION_CATEGORIES.includes(p.category) ? p.category : 'Geopolitics';
    const c = stats.byCategory[cat];
    c.total++;
    const out = p.outcome || 'pending';
    if (out === 'correct') {
      stats.correct++;
      c.correct++;
    } else if (out === 'wrong') {
      stats.wrong++;
      c.wrong++;
    } else {
      stats.pending++;
      c.pending++;
    }
  }

  stats.resolved = stats.correct + stats.wrong;
  stats.accuracyPct = stats.resolved > 0 ? Math.round((stats.correct / stats.resolved) * 1000) / 10 : null;

  for (const cat of PREDICTION_CATEGORIES) {
    const c = stats.byCategory[cat];
    c.resolved = c.correct + c.wrong;
    c.accuracyPct = c.resolved > 0 ? Math.round((c.correct / c.resolved) * 1000) / 10 : null;
  }

  return stats;
}
