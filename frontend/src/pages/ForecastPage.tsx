import { useEffect, useState } from 'react';

import { fetchForecast } from '../api/client';
import type { ForecastResponse } from '../types';

export function ForecastPage() {
  const [data, setData] = useState<ForecastResponse | null>(null);
  const [error, setError] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    fetchForecast()
      .then((response) => {
        setData(response);
        setError('');
      })
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <p>Loading forecast...</p>;
  }

  if (error) {
    return <p role="alert">Forecast error: {error}</p>;
  }

  if (!data) {
    return <p>No forecast data available.</p>;
  }

  return (
    <section>
      <h2>Liquidity Forecast</h2>
      <p>Model: {data.model_version}</p>
      <table>
        <thead>
          <tr>
            <th>Date</th>
            <th>Predicted Balance</th>
            <th>Lower Bound</th>
            <th>Upper Bound</th>
          </tr>
        </thead>
        <tbody>
          {data.points.map((point) => (
            <tr key={point.as_of_date}>
              <td>{point.as_of_date}</td>
              <td>{point.predicted_balance.toLocaleString()}</td>
              <td>{point.lower_bound.toLocaleString()}</td>
              <td>{point.upper_bound.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
