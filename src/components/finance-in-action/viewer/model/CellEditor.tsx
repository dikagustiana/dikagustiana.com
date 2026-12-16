/**
 * Editing an assumption cell in place (brief §5.6). Typed in the house
 * format; a percentage row takes its figure in per cent. Enter commits,
 * Escape cancels, and nothing typed here leaves the page.
 *
 * The input itself is CellInput, which another workbook (an Industry
 * Blueprint's business plan) uses with its own number format: there Enter
 * commits and moves down, Tab commits and moves across, and leaving the cell
 * commits what was typed, as a spreadsheet does.
 */
import { useEffect, useId, useRef, useState } from 'react';
import { decimalsFor, formatNumber, isRatioRow, parseHouseNumber } from '@/lib/finance-in-action/format';
import { PERCENT } from '@/lib/finance-in-action/layout';
import type { GridMove } from './ModelGrid';
import type { ModelView } from './useModelView';

const HOUSE_ERROR = 'Type a number: a point for thousands, a comma for decimals';

export interface CellInputProps {
  /** The input's accessible name. */
  label: string;
  /** What the input opens with. */
  start: string;
  /** The typed text as a number, or null when it is not one. */
  parse: (text: string) => number | null;
  /** A number was committed; `move` is where the selection goes next. */
  onCommit: (value: number, move?: GridMove) => void;
  onCancel: () => void;
  /** Said under the input when what was typed is not a number. */
  errorText: string;
  /** Enter moves down and Tab across after committing. */
  moves?: boolean;
  /** Leaving the input commits a number (and cancels anything else) instead of cancelling. */
  commitOnBlur?: boolean;
  /** The caret goes after the text instead of selecting it: the reader has started typing. */
  typed?: boolean;
}

export function CellInput({ label, start, parse, onCommit, onCancel, errorText, moves = false, commitOnBlur = false, typed = false }: CellInputProps) {
  const [text, setText] = useState(start);
  const [error, setError] = useState(false);
  const ref = useRef<HTMLInputElement>(null);
  const done = useRef(false);
  const errorId = useId();

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    el.focus();
    if (typed) el.setSelectionRange(el.value.length, el.value.length);
    else el.select();
  }, [typed]);

  const commit = (move?: GridMove) => {
    const v = parse(text);
    if (v === null) {
      setError(true);
      return;
    }
    done.current = true;
    onCommit(v, move);
  };
  const cancel = () => {
    done.current = true;
    onCancel();
  };

  return (
    <div className="relative">
      <input
        ref={ref}
        value={text}
        inputMode="decimal"
        aria-label={label}
        aria-invalid={error}
        aria-describedby={error ? errorId : undefined}
        onChange={(e) => {
          setText(e.target.value);
          setError(false);
        }}
        onKeyDown={(e) => {
          if (e.key === 'Enter') {
            e.preventDefault();
            commit(moves ? { dr: 1, dc: 0 } : undefined);
          } else if (e.key === 'Escape') {
            e.preventDefault();
            // Full screen waits: Escape here only gives up the typing.
            if (moves) e.stopPropagation();
            cancel();
          } else if (e.key === 'Tab' && moves) {
            e.preventDefault();
            commit({ dr: 0, dc: e.shiftKey ? -1 : 1 });
          }
        }}
        onBlur={() => {
          if (done.current) return;
          if (!commitOnBlur) return cancel();
          const v = parse(text);
          done.current = true;
          if (v === null) onCancel();
          else onCommit(v);
        }}
        className="h-11 w-full min-w-[6rem] border-2 border-fia-edited bg-background px-2 text-right tabular-nums text-foreground focus-visible:outline-none"
      />
      {error && (
        <span id={errorId} role="alert" className="absolute right-0 top-full z-20 whitespace-nowrap rounded bg-popover px-2 py-1 text-xs text-destructive shadow">
          {errorText}
        </span>
      )}
    </div>
  );
}

export function CellEditor({ view, cellKey, close }: { view: ModelView; cellKey: string; close: () => void }) {
  const row = view.rowOf(cellKey);
  const current = view.values.get(cellKey);
  const ratio = row ? isRatioRow(row) : false;
  const start = typeof current === 'number' ? (ratio ? current * PERCENT : current) : null;
  return (
    <CellInput
      label={`${row?.label ?? 'Assumption'}, new value${ratio ? ' in per cent' : ''}`}
      start={start === null ? '' : formatNumber(start, decimalsFor(start))}
      parse={(text) => parseHouseNumber(text, ratio)}
      onCommit={(v) => {
        view.edit(cellKey, v);
        close();
      }}
      onCancel={close}
      errorText={HOUSE_ERROR}
    />
  );
}
