// Shared Design System Constants & Easing Utilities for BSNL Documentary

export const PALETTE = {
  bgPrimary: '#07111F',
  bgSecondary: '#101E30',
  bgCard: '#16263A',
  bsnlOrange: '#F58220',
  bsnlYellow: '#FDBB30',
  jioBlue: '#0066CC',
  jioCyan: '#00D4FF',
  lossRed: '#FF4545',
  gainGreen: '#20D68A',
  textPrimary: '#F5F7FA',
  textSecondary: '#A8B3C2',
  gridMuted: '#25374B',
};

export function clamp01(v) {
  return Math.max(0, Math.min(1, v));
}

export function seg(t, start, end) {
  if (end <= start) return t >= end ? 1 : 0;
  return clamp01((t - start) / (end - start));
}

export function easeOutCubic(x) {
  const t = clamp01(x);
  return 1 - Math.pow(1 - t, 3);
}

export function easeOutQuint(x) {
  const t = clamp01(x);
  return 1 - Math.pow(1 - t, 5);
}

export function easeInOutCubic(x) {
  const t = clamp01(x);
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
}

export function easeOutBack(x, s = 1.15) {
  const t = clamp01(x);
  const c3 = s + 1;
  return 1 + c3 * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2);
}

export function lerp(a, b, t) {
  return a + (b - a) * t;
}

// Indian numbering format (e.g. 14,904 or 97,906 or 1,00,000)
export function formatIndianNumber(val) {
  const n = Math.round(val);
  return n.toLocaleString('en-IN');
}

// Apply clean mask/slide reveal to an HTML element
export function applyReveal(el, progress, yOffset = 18) {
  if (!el) return;
  const p = easeOutCubic(progress);
  el.style.opacity = p.toFixed(4);
  el.style.transform = `translate3d(0, ${((1 - p) * yOffset).toFixed(2)}px, 0)`;
}

export function applyClipRevealX(el, progress) {
  if (!el) return;
  const p = easeOutQuint(progress);
  const rightPct = ((1 - p) * 100).toFixed(2);
  el.style.clipPath = `inset(0 ${rightPct}% 0 0)`;
  el.style.opacity = Math.min(1, p * 2.5).toFixed(4);
}
