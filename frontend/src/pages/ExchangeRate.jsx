

import { useEffect, useState } from 'react'

import {
    DollarSign,
    BrainCircuit,
    Target,
    Activity,
    AlertTriangle,
    TrendingUp,
} from 'lucide-react'

import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
} from 'recharts'


// STEP 1: Retrieve historical exchange-rate observations

async function fetchExchangeRateData() {

    const parameters = new URLSearchParams({
        indicator_code: 'PA.NUS.FCRF',
        source_name: 'World Bank',
        limit: '500',
        offset: '0',
    })

    const response = await fetch(
        `/api/v1/observations/dashboard?${parameters.toString()}`
    )

    if (!response.ok) {
        throw new Error('Unable to retrieve exchange-rate observations')
    }

    const observations = await response.json()

    return observations
}


// STEP 2: Retrieve the exchange-rate forecast

async function fetchExchangeRateForecast() {

    const response = await fetch(
        '/api/v1/exchange-rate-forecast/'
    )

    if (!response.ok) {
        throw new Error('Unable to retrieve exchange-rate forecast')
    }

    const forecast = await response.json()

    return forecast
}


// STEP 3: Prepare historical observations for the chart

function prepareExchangeRateChartData(observations) {

    const chartData = observations.map((observation) => {

        const year = new Date(
            `${observation.period_end}T00:00:00`
        ).getFullYear()

        return {
            year: year,
            exchangeRate: Number(observation.value),
            forecastRate: null,
            status: observation.observation_status,
        }

    })

    chartData.sort((first, second) => {
        return first.year - second.year
    })

    return chartData
}


// STEP 4: Prepare historical and forecast chart values

function prepareForecastChartData(historicalData, forecast) {

    const chartData = historicalData.map((observation) => {

        return {
            ...observation,
            forecastRate: null,
        }

    })

    if (chartData.length === 0) {
        return chartData
    }

    const latestObservation = chartData[chartData.length - 1]

    // Use the latest historical rate as the starting point
    // of the forecast line.

    latestObservation.forecastRate =
        latestObservation.exchangeRate

    // Add the model's implied exchange-rate estimate.

    chartData.push({
        year: forecast.forecast_year,
        exchangeRate: null,
        forecastRate: forecast.predicted_exchange_rate,
        status: 'Experimental Forecast',
    })

    return chartData
}


// STEP 5: Store the completed model evaluation

const forecastingResults = [

    {
        model: 'Historical Mean',
        mae: 16.5080,
        rmse: 18.8328,
        best: false,
    },

    {
        model: 'Naive Depreciation',
        mae: 15.4138,
        rmse: 20.0310,
        best: false,
    },

    {
        model: 'Linear Regression',
        mae: 13.8033,
        rmse: 17.5842,
        best: true,
    },

]


// STEP 6: Exchange Rate page component

function ExchangeRate() {

    const [exchangeRateData, setExchangeRateData] = useState([])

    const [forecast, setForecast] = useState(null)

    const [loading, setLoading] = useState(true)

    const [error, setError] = useState('')


    // STEP 7: Retrieve historical and forecast data when the page opens

    useEffect(() => {

        async function loadExchangeRateData() {

            try {

                setLoading(true)
                setError('')

                const observations = await fetchExchangeRateData()

                const forecastResult = await fetchExchangeRateForecast()

                const chartData = prepareExchangeRateChartData(
                    observations
                )

                setExchangeRateData(chartData)

                setForecast(forecastResult)

            } catch (error) {

                setError(error.message)

            } finally {

                setLoading(false)

            }

        }

        loadExchangeRateData()

    }, [])


    // STEP 8: Identify the latest historical observation

    const latestExchangeRate = exchangeRateData.length > 0
        ? exchangeRateData[exchangeRateData.length - 1]
        : null


    // STEP 9: Prepare the combined historical and forecast chart

    const forecastChartData = forecast
        ? prepareForecastChartData(exchangeRateData, forecast)
        : exchangeRateData


    // STEP 10: Display the Exchange Rate page

    return (

        <div className="space-y-8">

            {/* PAGE HEADING */}

            <div>

                <div className="flex items-center gap-3">

                    <DollarSign
                        size={28}
                        className="text-blue-600"
                    />

                    <h1 className="text-2xl font-bold text-slate-800">
                        Exchange Rate Analysis
                    </h1>

                </div>

                <p className="mt-2 text-sm text-slate-500">
                    Historical analysis, machine learning evaluation,
                    and experimental forecasting of Ghana's official
                    annual exchange rate.
                </p>

            </div>


            {loading && (

                <p className="text-sm text-blue-600">
                    Retrieving historical observations and forecast results...
                </p>

            )}


            {error && (

                <p className="text-sm text-red-600">
                    {error}
                </p>

            )}


            {!loading && !error && (

                <>

                    {/* SECTION 1: LATEST HISTORICAL OBSERVATION */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <p className="text-sm text-slate-500">
                            Latest Official Exchange Rate
                        </p>

                        <h2 className="mt-3 text-3xl font-bold text-slate-800">

                            {latestExchangeRate
                                ? latestExchangeRate.exchangeRate.toFixed(4)
                                : '—'
                            }

                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            GHS per US dollar
                        </p>

                        <p className="mt-2 text-xs text-slate-500">

                            {latestExchangeRate
                                ? `Reporting year: ${latestExchangeRate.year} | Status: ${latestExchangeRate.status}`
                                : 'No observation available'
                            }

                        </p>

                    </div>


                    {/* SECTION 2: 2026 FORECAST */}

                    <div className="rounded-xl border border-blue-200 bg-white p-6 shadow-sm">

                        <div className="flex flex-wrap items-center justify-between gap-3">

                            <div className="flex items-center gap-3">

                                <TrendingUp
                                    size={25}
                                    className="text-blue-600"
                                />

                                <div>

                                    <h2 className="text-lg font-semibold text-slate-800">
                                        Exchange Rate Forecast
                                    </h2>

                                    <p className="mt-1 text-sm text-slate-500">
                                        Experimental benchmark for {forecast.forecast_year}
                                    </p>

                                </div>

                            </div>

                            <span className="rounded-full bg-amber-100 px-3 py-1 text-xs font-medium text-amber-800">
                                Experimental benchmark
                            </span>

                        </div>


                        <div className="mt-6 grid grid-cols-1 gap-5 md:grid-cols-2">

                            <div className="rounded-lg bg-slate-50 p-5">

                                <p className="text-sm text-slate-500">
                                    Predicted Annual Depreciation
                                </p>

                                <h3 className="mt-2 text-3xl font-bold text-blue-700">

                                    {forecast.predicted_depreciation.toFixed(4)}%

                                </h3>

                                <p className="mt-2 text-xs text-slate-500">
                                    Forecast exchange-rate movement
                                </p>

                            </div>


                            <div className="rounded-lg bg-slate-50 p-5">

                                <p className="text-sm text-slate-500">
                                    Implied Exchange Rate
                                </p>

                                <h3 className="mt-2 text-3xl font-bold text-slate-800">

                                    {forecast.predicted_exchange_rate.toFixed(4)}

                                </h3>

                                <p className="mt-2 text-xs text-slate-500">
                                    GHS per US dollar
                                </p>

                            </div>

                        </div>


                        <div className="mt-5 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">

                            <div>

                                <p className="text-xs text-slate-500">
                                    Forecast Model
                                </p>

                                <p className="mt-1 font-semibold text-slate-800">
                                    {forecast.model}
                                </p>

                            </div>


                            <div>

                                <p className="text-xs text-slate-500">
                                    Training Period
                                </p>

                                <p className="mt-1 font-semibold text-slate-800">
                                    {forecast.training_start_year}–{forecast.training_end_year}
                                </p>

                            </div>


                            <div>

                                <p className="text-xs text-slate-500">
                                    Training Observations
                                </p>

                                <p className="mt-1 font-semibold text-slate-800">
                                    {forecast.training_observations}
                                </p>

                            </div>


                            <div>

                                <p className="text-xs text-slate-500">
                                    Data Source
                                </p>

                                <p className="mt-1 font-semibold text-slate-800">
                                    {forecast.source}
                                </p>

                            </div>

                        </div>


                        <div className="mt-6 rounded-lg bg-blue-50 p-5">

                            <h3 className="font-semibold text-blue-900">
                                Forecast Interpretation
                            </h3>

                            <p className="mt-2 text-sm leading-6 text-blue-900">

                                The Linear Regression benchmark estimates
                                annual depreciation of approximately
                                {` ${forecast.predicted_depreciation.toFixed(2)}% `}
                                for {forecast.forecast_year}. Applying this
                                predicted movement to the latest exchange
                                rate of GH₵{forecast.latest_exchange_rate.toFixed(4)}
                                per US dollar produces an implied exchange
                                rate of approximately GH₵
                                {forecast.predicted_exchange_rate.toFixed(4)}
                                per US dollar.

                            </p>

                            <p className="mt-3 text-sm leading-6 text-blue-900">

                                This is an experimental statistical benchmark.
                                It does not incorporate a full set of
                                macroeconomic drivers, monetary policy,
                                capital flows, or unexpected market shocks.
                                It should not be interpreted as an official
                                exchange-rate projection.

                            </p>

                        </div>


                        <p className="mt-4 text-xs leading-5 text-slate-500">

                            Source: {forecast.source}.
                            Observation classification: {forecast.observation_status}.
                            Forecast target: {forecast.forecast_target}.
                            The underlying observations are classified as
                            Unclassified and should not be interpreted as
                            verified actual observations.

                        </p>

                    </div>


                    {/* SECTION 3: HISTORICAL AND FORECAST CHART */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <h2 className="text-lg font-semibold text-slate-800">
                            Historical Exchange Rate and {forecast.forecast_year} Forecast
                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            Annual average Ghana cedis per US dollar.
                            The forecast segment is shown separately.
                        </p>


                        <div className="mt-6 h-80">

                            <ResponsiveContainer
                                width="100%"
                                height="100%"
                            >

                                <LineChart data={forecastChartData}>

                                    <CartesianGrid strokeDasharray="3 3" />

                                    <XAxis
                                        dataKey="year"
                                        tick={{ fontSize: 12 }}
                                    />

                                    <YAxis
                                        domain={['auto', 'auto']}
                                        tick={{ fontSize: 12 }}
                                    />

                                    <Tooltip
                                        formatter={(value, name) => {

                                            if (value === null || value === undefined) {
                                                return ['—', name]
                                            }

                                            return [
                                                Number(value).toFixed(4),
                                                name
                                            ]

                                        }}
                                    />

                                    <Line
                                        type="monotone"
                                        dataKey="exchangeRate"
                                        stroke="#16a34a"
                                        strokeWidth={2}
                                        dot={false}
                                        connectNulls={false}
                                        name="Historical exchange rate"
                                    />

                                    <Line
                                        type="monotone"
                                        dataKey="forecastRate"
                                        stroke="#f97316"
                                        strokeWidth={3}
                                        strokeDasharray="7 5"
                                        dot={{ r: 5 }}
                                        connectNulls={false}
                                        name="Forecast exchange rate"
                                    />

                                </LineChart>

                            </ResponsiveContainer>

                        </div>


                        <div className="mt-4 flex flex-wrap gap-5 text-xs text-slate-600">

                            <div className="flex items-center gap-2">

                                <span className="h-1 w-6 rounded bg-green-600"></span>

                                Historical observations

                            </div>


                            <div className="flex items-center gap-2">

                                <span className="h-1 w-6 rounded bg-orange-500"></span>

                                Experimental forecast

                            </div>

                        </div>

                    </div>


                    {/* SECTION 4: FORECASTING MODEL EVALUATION */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <div className="flex items-center gap-3">

                            <BrainCircuit
                                size={24}
                                className="text-blue-600"
                            />

                            <div>

                                <h2 className="text-lg font-semibold text-slate-800">
                                    Exchange Rate Forecasting Model Evaluation
                                </h2>

                                <p className="mt-1 text-sm text-slate-500">
                                    Historical expanding-window evaluation:
                                    2011–2025 (15 forecasts)
                                </p>

                            </div>

                        </div>


                        {/* MODEL EVALUATION TABLE */}

                        <div className="mt-6 overflow-x-auto">

                            <table className="w-full text-left text-sm">

                                <thead className="border-b border-slate-200 bg-slate-50">

                                    <tr>

                                        <th className="px-4 py-3 font-semibold text-slate-600">
                                            Forecasting Model
                                        </th>

                                        <th className="px-4 py-3 font-semibold text-slate-600">
                                            MAE
                                        </th>

                                        <th className="px-4 py-3 font-semibold text-slate-600">
                                            RMSE
                                        </th>

                                        <th className="px-4 py-3 font-semibold text-slate-600">
                                            Assessment
                                        </th>

                                    </tr>

                                </thead>


                                <tbody>

                                    {forecastingResults.map((result) => (

                                        <tr
                                            key={result.model}
                                            className="border-b border-slate-100"
                                        >

                                            <td className="px-4 py-4 font-medium text-slate-800">
                                                {result.model}
                                            </td>

                                            <td className="px-4 py-4 text-slate-700">
                                                {result.mae.toFixed(4)}
                                            </td>

                                            <td className="px-4 py-4 text-slate-700">
                                                {result.rmse.toFixed(4)}
                                            </td>

                                            <td className="px-4 py-4">

                                                {result.best ? (

                                                    <span className="rounded-full bg-green-100 px-3 py-1 text-xs font-medium text-green-700">
                                                        Best benchmark
                                                    </span>

                                                ) : (

                                                    <span className="text-xs text-slate-500">
                                                        Compared model
                                                    </span>

                                                )}

                                            </td>

                                        </tr>

                                    ))}

                                </tbody>

                            </table>

                        </div>


                        {/* EVALUATION METRIC EXPLANATIONS */}

                        <div className="mt-6 grid grid-cols-1 gap-4 md:grid-cols-2">

                            <div className="rounded-lg bg-slate-50 p-4">

                                <div className="flex items-center gap-2">

                                    <Target
                                        size={19}
                                        className="text-blue-600"
                                    />

                                    <h3 className="font-semibold text-slate-800">
                                        Mean Absolute Error (MAE)
                                    </h3>

                                </div>

                                <p className="mt-2 text-sm text-slate-600">
                                    Measures the average absolute difference
                                    between predicted and observed annual
                                    exchange-rate depreciation or appreciation.
                                    Lower values indicate better accuracy.
                                </p>

                            </div>


                            <div className="rounded-lg bg-slate-50 p-4">

                                <div className="flex items-center gap-2">

                                    <Activity
                                        size={19}
                                        className="text-blue-600"
                                    />

                                    <h3 className="font-semibold text-slate-800">
                                        Root Mean Squared Error (RMSE)
                                    </h3>

                                </div>

                                <p className="mt-2 text-sm text-slate-600">
                                    Measures forecast errors while giving
                                    greater weight to larger errors.
                                    Lower values indicate better performance.
                                </p>

                            </div>

                        </div>


                        {/* MODEL EVALUATION CONCLUSION */}

                        <div className="mt-6 rounded-lg border border-blue-100 bg-blue-50 p-5">

                            <h3 className="font-semibold text-blue-900">
                                Model Evaluation Finding
                            </h3>

                            <p className="mt-2 text-sm leading-6 text-blue-900">

                                Linear Regression achieved the lowest
                                MAE (13.8033) and RMSE (17.5842) among
                                the three evaluated approaches.

                                It therefore performed best in this
                                historical comparison.

                            </p>

                            <p className="mt-3 text-sm leading-6 text-blue-900">

                                However, the errors remain substantial.
                                The model should be treated as the best
                                of the tested benchmarks, not as a
                                production-ready exchange-rate forecasting
                                system.

                            </p>

                        </div>


                        {/* 2025 FORECAST ERROR ANALYSIS */}

                        <div className="mt-6 rounded-lg border border-amber-200 bg-amber-50 p-5">

                            <div className="flex items-center gap-2">

                                <AlertTriangle
                                    size={20}
                                    className="text-amber-700"
                                />

                                <h3 className="font-semibold text-amber-900">
                                    Significant Forecast Error: 2025
                                </h3>

                            </div>


                            <div className="mt-4 grid grid-cols-1 gap-4 md:grid-cols-3">

                                <div>

                                    <p className="text-xs text-amber-800">
                                        Observed movement
                                    </p>

                                    <p className="mt-1 text-xl font-bold text-amber-950">
                                        -11.459%
                                    </p>

                                    <p className="text-xs text-amber-800">
                                        Appreciation
                                    </p>

                                </div>


                                <div>

                                    <p className="text-xs text-amber-800">
                                        Model forecast
                                    </p>

                                    <p className="mt-1 text-xl font-bold text-amber-950">
                                        27.877%
                                    </p>

                                    <p className="text-xs text-amber-800">
                                        Depreciation
                                    </p>

                                </div>


                                <div>

                                    <p className="text-xs text-amber-800">
                                        Forecast error
                                    </p>

                                    <p className="mt-1 text-xl font-bold text-amber-950">
                                        39.3363 pp
                                    </p>

                                    <p className="text-xs text-amber-800">
                                        Absolute error
                                    </p>

                                </div>

                            </div>


                            <p className="mt-4 text-sm leading-6 text-amber-900">

                                The model forecast depreciation when
                                the observed annual movement was
                                appreciation. This illustrates the
                                difficulty of predicting sudden changes
                                in exchange-rate movements.

                            </p>

                        </div>


                        <p className="mt-4 text-xs leading-5 text-slate-500">

                            MAE and RMSE are expressed in annual
                            exchange-rate movement percentage points.
                            Evaluation covers 15 expanding-window
                            one-step-ahead forecasts from 2011 through
                            2025. These historical evaluation results
                            are separate from the full-series model
                            training used for the {forecast.forecast_year}
                            forecast. The underlying World Bank
                            observations are classified as Unclassified.

                        </p>

                    </div>


                    {/* SECTION 5: DATA INFORMATION */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <h2 className="text-lg font-semibold text-slate-800">
                            Data Information
                        </h2>

                        <div className="mt-4 grid grid-cols-1 gap-4 md:grid-cols-3">

                            <div>

                                <p className="text-xs text-slate-500">
                                    Data Source
                                </p>

                                <p className="mt-1 font-medium text-slate-800">
                                    World Bank
                                </p>

                            </div>


                            <div>

                                <p className="text-xs text-slate-500">
                                    Observations Retrieved
                                </p>

                                <p className="mt-1 font-medium text-slate-800">
                                    {exchangeRateData.length}
                                </p>

                            </div>


                            <div>

                                <p className="text-xs text-slate-500">
                                    Data Frequency
                                </p>

                                <p className="mt-1 font-medium text-slate-800">
                                    Annual
                                </p>

                            </div>

                        </div>


                        <p className="mt-5 text-xs text-slate-500">

                            Indicator: PA.NUS.FCRF.
                            This is an annual average official exchange
                            rate, not a live market rate.
                            Unclassified observations should not be
                            interpreted as verified actuals.

                        </p>

                    </div>

                </>

            )}

        </div>

    )

}

export default ExchangeRate
