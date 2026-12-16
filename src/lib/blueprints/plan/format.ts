/**
 * Number display and entry for a blueprint's business plan, as the mockup does them
 * (mockup/Detail.dc.html fmtN, show, parseUser): 1,234.5, negatives in parentheses, a fraction
 * formatted pct shown as 12.3%, a multiple as 1.85×. Errors show their code; text shows as written.
 */
import { isErr, type Value } from '@/lib/finance-in-action/engine';
import type { PlanFormat } from './types';

/** x to dp decimals with thousands commas; negatives in parentheses; a value that rounds to zero is not negative. */
export function fmtN(x: number, dp: number, suffix = ''): string {
  const p = Math.pow(10, dp);
  const r = Math.round(Math.abs(x) * p) / p;
  const neg = x < 0 && r !== 0;
  const s = r.toFixed(dp).replace(/\B(?=(\d{3})+(?!\d))/g, ',') + suffix;
  return neg ? `(${s})` : s;
}

/** A cell's value as the grid shows it. */
export function show(v: Value | undefined, f: PlanFormat): string {
  if (v === null || v === undefined) return '';
  if (isErr(v)) return v.err;
  if (typeof v === 'string') return v;
  if (typeof v === 'boolean') return v ? 'TRUE' : 'FALSE';
  if (f === 'pct') return fmtN(v * 100, 1, '%');
  if (f === 'x2') return fmtN(v, 2, '×');
  if (f === 'd2') return fmtN(v, 2);
  if (f === 'int') return fmtN(v, 0);
  return fmtN(v, 1);
}

/** What the editor opens with: the value as typed, a pct as its percentage to 2 dp. */
export const editText = (v: number, f: PlanFormat): string => String(f === 'pct' ? Math.round(v * 10000) / 100 : v);

/**
 * What the reader typed, as a number: commas, spaces, %, × and a Unicode minus are ignored;
 * (5) and -5 are negative; a pct entry is divided by 100. NaN when it is not a number.
 */
export function parseEntry(input: string, f: PlanFormat): number {
  let s = String(input).trim().replace(/\s/g, '').replace(/−/g, '-').replace(/[%×]/g, '').replace(/,/g, '');
  let neg = false;
  if (/^\(.*\)$/.test(s)) {
    neg = true;
    s = s.slice(1, -1);
  }
  if (s[0] === '-') {
    neg = !neg;
    s = s.slice(1);
  }
  if (!/^(\d+\.?\d*|\.\d+)$/.test(s)) return NaN;
  let n = parseFloat(s);
  if (neg) n = -n;
  if (f === 'pct') n /= 100;
  return n;
}

/** Rp {v / 1000, 1 dp} miliar: the KPI strip's money. */
export const rpMiliar = (v: number | null): string => (typeof v === 'number' ? `Rp ${fmtN(v / 1000, 1)} miliar` : '—');
