import { useState } from 'react';
import type { FormEvent } from 'react';

import { runStressSimulation } from '../api/client';
import type { StressResponse } from '../types';

export function StressPage() {
  const [scenarioName, setScenarioName] = useState('Deposit Run');
  const [severity, setSeverity] = useState<'low' | 'medium' | 'high'>('high');
  const [shockPercent, setShockPercent] = useState(30);
  const [data, setData] = useState<StressResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await runStressSimulation({
        scenario_name: scenarioName,
        severity,
        shock_percent: shockPercent,
      });
      setData(response);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section>
      <h2>Stress Testing Console</h2>
      <form onSubmit={onSubmit} className="form-grid">
        <label>
          Scenario
          <input value={scenarioName} onChange={(event) => setScenarioName(event.target.value)} minLength={3} required />
        </label>

        <label>
          Severity
          <select value={severity} onChange={(event) => setSeverity(event.target.value as 'low' | 'medium' | 'high')}>
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
          </select>
        </label>

        <label>
          Shock %
          <input
            type="number"
            value={shockPercent}
            min={1}
            max={100}
            onChange={(event) => setShockPercent(Number(event.target.value))}
            required
          />
        </label>

        <button type="submit" disabled={loading}>
          {loading ? 'Simulating...' : 'Run Simulation'}
        </button>
      </form>

      {error && <p role="alert">Stress test error: {error}</p>}

      {data && (
        <table>
          <thead>
            <tr>
              <th>Date</th>
              <th>Baseline</th>
              <th>Stressed</th>
            </tr>
          </thead>
          <tbody>
            {data.points.map((point) => (
              <tr key={point.as_of_date}>
                <td>{point.as_of_date}</td>
                <td>{point.baseline_balance.toLocaleString()}</td>
                <td>{point.stressed_balance.toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}
