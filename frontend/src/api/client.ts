import type { AnomalyResponse, ForecastResponse, StressResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000/api/v1';

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers: {
      'Content-Type': 'application/json',
      'X-Role': 'admin',
      ...(init?.headers ?? {}),
    },
  });

  if (!response.ok) {
    const body = await response.text();
    throw new Error(body || `Request failed: ${response.status}`);
  }

  return (await response.json()) as T;
}

export function fetchForecast(horizonDays = 7): Promise<ForecastResponse> {
  return request<ForecastResponse>(`/forecast?horizon_days=${horizonDays}`, { headers: { 'X-Role': 'analyst' } });
}

export function runStressSimulation(payload: {
  scenario_name: string;
  severity: 'low' | 'medium' | 'high';
  shock_percent: number;
}): Promise<StressResponse> {
  return request<StressResponse>('/stress/simulate', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
}

export function fetchAnomalies(limit = 10): Promise<AnomalyResponse> {
  return request<AnomalyResponse>(`/anomalies?limit=${limit}`, { headers: { 'X-Role': 'analyst' } });
}
