import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import { beforeEach, describe, expect, it, vi } from 'vitest';

import App from './App';

const mockFetch = vi.fn();
globalThis.fetch = mockFetch;

beforeEach(() => {
  mockFetch.mockReset();
  mockFetch.mockImplementation((url: string) => {
    if (url.includes('/forecast')) {
      return Promise.resolve(
        new Response(
          JSON.stringify({
            model_version: 'fallback-forecast-v1',
            horizon_days: 7,
            points: [
              { as_of_date: '2026-01-01', predicted_balance: 100, lower_bound: 90, upper_bound: 110 },
            ],
          }),
          { status: 200 },
        ),
      );
    }

    return Promise.resolve(new Response(JSON.stringify({ items: [] }), { status: 200 }));
  });
});

describe('App', () => {
  it('renders dashboard header', async () => {
    render(
      <MemoryRouter initialEntries={['/']}>
        <App />
      </MemoryRouter>,
    );

    expect(screen.getByText('Treasury Liquidity Stress Intelligence')).toBeInTheDocument();
    expect(await screen.findByText('Liquidity Forecast')).toBeInTheDocument();
  });
});
