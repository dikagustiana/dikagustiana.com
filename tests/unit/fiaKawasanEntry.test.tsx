/**
 * The industrial estate under Finance in Action's company models
 * (docs/prd/finance-restructure/v2.md §2 D): subsection B's header opens
 * /finance/kawasan only when VITE_WORLD_KAWASAN is on, and the Kawasan page's
 * breadcrumb reads Finance › Finance in Action › Industrial estate. The
 * address is unchanged. The flag is a build-time constant (src/lib/world/flag.ts),
 * so it is mocked here, both ways.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { screen, within } from '@testing-library/react';
import { makeQueryResult } from './helpers/renderWithProviders';
import { renderFiaPage } from './helpers/renderFiaPage';

vi.mock('@/integrations/supabase/client', () => ({
  supabase: {
    from: () => makeQueryResult([]),
    auth: {
      onAuthStateChange: () => ({ data: { subscription: { unsubscribe: () => {} } } }),
      getSession: async () => ({ data: { session: null } }),
      signOut: async () => ({ error: null }),
    },
  },
}));
const { flag } = vi.hoisted(() => ({ flag: { on: false } }));
vi.mock('@/lib/world/flag', () => ({
  get WORLD_KAWASAN() {
    return flag.on;
  },
}));
// The world itself (a WebGL engine) is not under test: the page's frame only.
vi.mock('@/components/world/WorldFrame', () => ({ default: () => <p>the world</p> }));

import FiaIndexPage from '@/pages/finance-in-action/FiaIndexPage';
import KawasanPage, { BREADCRUMBS } from '@/pages/world/KawasanPage';
import { COPY } from '@/lib/finance-in-action/copy';

const INDEX = '/finance/finance-in-action';
const subsectionB = async () => {
  const heading = await screen.findByRole('heading', { level: 2, name: COPY.companyModels });
  return heading.closest('section') as HTMLElement;
};

beforeEach(() => {
  flag.on = false;
});

describe('"Walk the industrial estate" in subsection B', () => {
  it('is drawn in the subsection header, to /finance/kawasan, when the flag is on', async () => {
    flag.on = true;
    renderFiaPage(<FiaIndexPage />, { path: INDEX, url: INDEX });
    const b = await subsectionB();
    const link = within(b).getByRole('link', { name: COPY.walkTheEstate });
    expect(link).toHaveAttribute('href', '/finance/kawasan');
    expect(link).toHaveTextContent('Walk the industrial estate →');
    // In the header, beside the heading, not further down the subsection.
    expect(link.parentElement).toBe(screen.getByRole('heading', { level: 2, name: COPY.companyModels }).parentElement);
  });

  it('draws nothing when the flag is off', async () => {
    renderFiaPage(<FiaIndexPage />, { path: INDEX, url: INDEX });
    await subsectionB();
    expect(screen.queryByRole('link', { name: /industrial estate/i })).toBeNull();
    expect(document.querySelector('[data-fia-kawasan]')).toBeNull();
    expect(document.querySelector('a[href="/finance/kawasan"]')).toBeNull();
  });
});

describe('the Kawasan page breadcrumb', () => {
  it('reads Finance › Finance in Action › Industrial estate, at the same address', async () => {
    expect(BREADCRUMBS).toEqual([
      { label: 'Finance', path: '/finance' },
      { label: 'Finance in Action', path: INDEX },
      { label: 'Industrial estate', path: '/finance/kawasan' },
    ]);
    flag.on = true;
    renderFiaPage(<KawasanPage />, { path: '/finance/kawasan', url: '/finance/kawasan' });
    await screen.findByText('the world');
    const trail = screen.getByText('Industrial estate').closest('nav') as HTMLElement;
    expect(within(trail).getByRole('link', { name: 'Finance' })).toHaveAttribute('href', '/finance');
    expect(within(trail).getByRole('link', { name: 'Finance in Action' })).toHaveAttribute('href', INDEX);
    expect(trail).not.toHaveTextContent('Kawasan Industri');
  });
});
