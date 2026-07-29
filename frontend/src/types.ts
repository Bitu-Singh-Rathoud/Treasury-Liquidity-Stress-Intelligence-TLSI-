export type ForecastPoint = {
  as_of_date: string;
  predicted_balance: number;
  lower_bound: number;
  upper_bound: number;
};

export type ForecastResponse = {
  model_version: string;
  horizon_days: number;
  points: ForecastPoint[];
};

export type StressPoint = {
  as_of_date: string;
  baseline_balance: number;
  stressed_balance: number;
};

export type StressResponse = {
  scenario_name: string;
  severity: 'low' | 'medium' | 'high';
  shock_percent: number;
  points: StressPoint[];
};

export type AnomalyItem = {
  score: number;
  severity: string;
  reason: string;
  created_at: string;
};

export type AnomalyResponse = {
  items: AnomalyItem[];
};
