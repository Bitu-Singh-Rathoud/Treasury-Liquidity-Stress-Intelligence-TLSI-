import { Navigate, Route, Routes } from 'react-router-dom';

import { Layout } from './components/Layout';
import { AnomalyPage } from './pages/AnomalyPage';
import { ForecastPage } from './pages/ForecastPage';
import { StressPage } from './pages/StressPage';

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />} path="/">
        <Route index element={<ForecastPage />} />
        <Route element={<StressPage />} path="stress" />
        <Route element={<AnomalyPage />} path="anomalies" />
      </Route>
      <Route element={<Navigate replace to="/" />} path="*" />
    </Routes>
  );
}
