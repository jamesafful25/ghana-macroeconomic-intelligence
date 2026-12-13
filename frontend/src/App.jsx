

import { Routes, Route, Navigate } from 'react-router-dom'

import AppLayout from './layouts/AppLayout'

import Dashboard from './pages/Dashboard'
import EconomicIndicators from './pages/EconomicIndicators'
import GDPAnalysis from './pages/GDPAnalysis'
import InflationAnalysis from './pages/InflationAnalysis'
import ExchangeRate from './pages/ExchangeRate'
import RiskAnalysis from './pages/RiskAnalysis'
import AnomalyDetection from './pages/AnomalyDetection'
import Reports from './pages/Reports'


function App() {

  return (

    <Routes>

      <Route element={<AppLayout />}>

        <Route
          index
          element={<Navigate to="/dashboard" replace />}
        />

        <Route
          path="/dashboard"
          element={<Dashboard />}
        />

        <Route
          path="/indicators"
          element={<EconomicIndicators />}
        />

        <Route
          path="/gdp-analysis"
          element={<GDPAnalysis />}
        />

        <Route
          path="/inflation-analysis"
          element={<InflationAnalysis />}
        />

        <Route
          path="/exchange-rate"
          element={<ExchangeRate />}
        />

        <Route
          path="/risk-analysis"
          element={<RiskAnalysis />}
        />

        <Route
          path="/anomaly-detection"
          element={<AnomalyDetection />}
        />

        <Route
          path="/reports"
          element={<Reports />}
        />

        <Route
          path="*"
          element={<Navigate to="/dashboard" replace />}
        />

      </Route>

    </Routes>

  )

}


export default App
