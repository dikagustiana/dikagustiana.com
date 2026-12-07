/**
 * A shared section link (#section-N-…) must land on that heading. The essay
 * body renders after the fetch, so the browser's own jump-to-hash runs before
 * the heading exists; ArticleBody jumps once its headings are in the DOM.
 */

import { afterEach, describe, it, expect, vi } from 'vitest';
import { render } from '@testing-library/react';
import { ArticleBody } from '@/components/editorial/ArticleBody';

const DOC = '<h2>Where we are</h2><p>Prose.</p><h2>Who pays</h2><p>Prose.</p>';

afterEach(() => {
  window.history.replaceState(null, '', '/');
  vi.restoreAllMocks();
});

describe('ArticleBody deep links', () => {
  it('scrolls to the heading named in the URL hash once the body renders', async () => {
    window.history.replaceState(null, '', '/essay#section-2-who-pays');
    const scrolled: string[] = [];
    Element.prototype.scrollIntoView = vi.fn(function (this: Element) {
      scrolled.push(this.id);
    });

    render(<ArticleBody content={DOC} />);
    await new Promise((r) => requestAnimationFrame(() => r(null)));

    expect(scrolled).toEqual(['section-2-who-pays']);
  });

  it('does nothing without a hash', async () => {
    const spy = vi.fn();
    Element.prototype.scrollIntoView = spy;

    render(<ArticleBody content={DOC} />);
    await new Promise((r) => requestAnimationFrame(() => r(null)));

    expect(spy).not.toHaveBeenCalled();
  });
});
