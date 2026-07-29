import { useEffect, useState } from 'react';

import { fetchAnomalies } from '../api/client';
import type { AnomalyResponse } from '../types';

export function AnomalyPage() {
  const [data, setData] = useState<AnomalyResponse>({ items: [] });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchAnomalies(20)
      .then((response) => {
        setData(response);
        setError('');
      })
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <section>
      <h2>Anomaly Monitor</h2>
      {loading && <p>Loading anomalies...</p>}
      {error && <p role="alert">Anomaly error: {error}</p>}

      {!loading && !error && (
        <table>
          <thead>
            <tr>
              <th>Time</th>
              <th>Score</th>
              <th>Severity</th>
              <th>Reason</th>
            </tr>
          </thead>
          <tbody>
            {data.items.map((item, index) => (
              <tr key={`${item.created_at}-${index}`}>
                <td>{new Date(item.created_at).toLocaleString()}</td>
                <td>{item.score}</td>
                <td>{item.severity}</td>
                <td>{item.reason}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}
