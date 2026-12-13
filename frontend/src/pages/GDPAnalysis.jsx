import { useEffect, useState } from 'react'

import {
    TrendingUp,
    BrainCircuit,
    Target,
    Activity,
    Sparkles,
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


// STEP 1: Retrieve historical GDP observations

async function fetchGDPData() {

    const parameters = new URLSearchParams({
        indicator_code: 'NY.GDP.MKTP.KD.ZG',
        source_name: 'World Bank',
        limit: '500',
        offset: '0',
    })

    const response = await fetch(
        `/api/v1/observations/dashboard?${parameters.toString()}`
    )

    if (!response.ok) {
        throw new Error('Unable to retrieve GDP observations')
    }

    const observations = await response.json()

    return observations
}


// STEP 2: Retrieve GDP forecast

async function fetchGDPForecast() {

    const response = await fetch(
        '/api/v1/gdp-forecast/'
    )

    if (!response.ok) {
        throw new Error('Unable to retrieve GDP forecast')
    }

    const forecast = await response.json()

    return forecast
}


// STEP 3: Prepare historical GDP observations

function prepareGDPChartData(observations) {

    const chartData = observations.map((observation) => {

        const year = new Date(
            `${observation.period_end}T00:00:00`
        ).getFullYear()

        return {
            year: year,
            growth: Number(observation.value),
            status: observation.observation_status,
            forecastGrowth: null,
        }

    })

    chartData.sort((first, second) => {
        return first.year - second.year
    })

    return chartData
}


// STEP 4: Combine historical data with forecast

function prepareGDPForecastChartData(historicalData, forecast) {

    const chartData = historicalData.map((observation) => {
        return {
            ...observation,
            forecastGrowth: null,
        }
    })

    if (chartData.length > 0) {

        const latestObservation = chartData[chartData.length - 1]

        latestObservation.forecastGrowth = latestObservation.growth

    }

    chartData.push({
        year: forecast.forecast_year,
        growth: null,
        status: 'Forecast',
        forecastGrowth: Number(forecast.predicted_growth),
    })

    return chartData
}


// STEP 5: Historical forecasting evaluation results

const forecastingResults = [

    {
        model: 'Historical Mean',
        mae: 2.6481,
        rmse: 3.4398,
        best: true,
    },

    {
        model: 'Transformed Regression',
        mae: 2.9818,
        rmse: 3.6312,
        best: false,
    },

    {
        model: 'Original Regression',
        mae: 3.2556,
        rmse: 3.8923,
        best: false,
    },

]


// STEP 6: GDP Analysis component

function GDPAnalysis() {

    const [gdpData, setGdpData] = useState([])

    const [gdpForecast, setGdpForecast] = useState(null)

    const [loading, setLoading] = useState(true)

    const [error, setError] = useState('')


    // STEP 7: Retrieve historical observations and forecast

    useEffect(() => {

        async function loadGDPData() {

            try {

                setLoading(true)
                setError('')

                const observations = await fetchGDPData()

                const forecast = await fetchGDPForecast()

                const chartData = prepareGDPChartData(
                    observations
                )

                setGdpData(chartData)

                setGdpForecast(forecast)

            } catch (error) {

                setError(error.message)

            } finally {

                setLoading(false)

            }

        }

        loadGDPData()

    }, [])


    // STEP 8: Identify latest historical observation

    const latestGDP = gdpData.length > 0
        ? gdpData[gdpData.length - 1]
        : null


    // STEP 9: Prepare combined chart data

    const combinedChartData = gdpForecast
        ? prepareGDPForecastChartData(gdpData, gdpForecast)
        : gdpData


    // STEP 10: Display GDP Analysis page

    return (

        <div className="space-y-8">

            {/* Page heading */}

            <div>

                <div className="flex items-center gap-3">

                    <TrendingUp
                        size={28}
                        className="text-blue-600"
                    />

                    <h1 className="text-2xl font-bold text-slate-800">
                        GDP Growth Analysis
                    </h1>

                </div>

                <p className="mt-2 text-sm text-slate-500">
                    Historical analysis, forecasting evaluation and
                    benchmark forecast of Ghana's annual real GDP growth.
                </p>

            </div>


            {loading && (

                <p className="text-sm text-blue-600">
                    Retrieving GDP observations and forecast...
                </p>

            )}


            {error && (

                <div className="rounded-lg border border-red-200 bg-red-50 p-4">

                    <p className="text-sm text-red-700">
                        {error}
                    </p>

                </div>

            )}


            {!loading && !error && (

                <>


                    {/* SECTION 1: Latest GDP observation */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <div className="flex items-center gap-3">

                            <Activity
                                size={22}
                                className="text-blue-600"
                            />

                            <p className="text-sm text-slate-500">
                                Latest GDP Growth Observation
                            </p>

                        </div>

                        <h2 className="mt-3 text-3xl font-bold text-slate-800">

                            {latestGDP
                                ? `${latestGDP.growth.toFixed(4)}%`
                                : '—'
                            }

                        </h2>

                        <p className="mt-2 text-xs text-slate-500">

                            {latestGDP
                                ? `Reporting year: ${latestGDP.year} | Status: ${latestGDP.status}`
                                : 'No observation available'
                            }

                        </p>

                    </div>


                    {/* SECTION 2: GDP benchmark forecast */}

                    {gdpForecast && (

                        <div className="rounded-xl border border-blue-200 bg-white p-6 shadow-sm">

                            <div className="flex flex-wrap items-center justify-between gap-3">

                                <div className="flex items-center gap-3">

                                    <Sparkles
                                        size={23}
                                        className="text-blue-600"
                                    />

                                    <div>

                                        <h2 className="text-lg font-semibold text-slate-800">
                                            GDP Growth Benchmark Forecast
                                        </h2>

                                        <p className="mt-1 text-sm text-slate-500">
                                            Forecast for {gdpForecast.forecast_year}
                                        </p>

                                    </div>

                                </div>

                                <span className="rounded-full bg-amber-100 px-3 py-1 text-xs font-medium text-amber-800">
                                    {gdpForecast.model_status}
                                </span>

                            </div>


                            <div className="mt-5 grid grid-cols-1 gap-5 md:grid-cols-3">

                                <div>

                                    <p className="text-sm text-slate-500">
                                        Predicted GDP Growth
                                    </p>

                                    <p className="mt-2 text-4xl font-bold text-blue-700">
                                        {Number(gdpForecast.predicted_growth).toFixed(4)}%
                                    </p>

                                </div>


                                <div>

                                    <p className="text-sm text-slate-500">
                                        Benchmark Model
                                    </p>

                                    <p className="mt-2 text-xl font-semibold text-slate-800">
                                        {gdpForecast.model}
                                    </p>

                                </div>


                                <div>

                                    <p className="text-sm text-slate-500">
                                        Training Period
                                    </p>

                                    <p className="mt-2 text-xl font-semibold text-slate-800">
                                        {gdpForecast.training_start_year}–{gdpForecast.training_end_year}
                                    </p>

                                    <p className="mt-1 text-xs text-slate-500">
                                        {gdpForecast.training_observations} observations
                                    </p>

                                </div>

                            </div>


                            <div className="mt-5 rounded-lg bg-slate-50 p-4">

                                <h3 className="font-semibold text-slate-800">
                                    Forecast Interpretation
                                </h3>

                                <p className="mt-2 text-sm leading-6 text-slate-600">

                                    The Historical Mean benchmark uses the
                                    average of World Bank GDP growth observations
                                    from {gdpForecast.training_start_year}
                                    to {gdpForecast.training_end_year}.

                                    It produces a {gdpForecast.forecast_year}
                                    benchmark estimate of
                                    {` ${Number(gdpForecast.predicted_growth).toFixed(4)}%`}.
                                    This is a reference point, not an official
                                    or production-ready forecast.

                                </p>

                                <p className="mt-3 text-xs leading-5 text-slate-500">

                                    Source: {gdpForecast.source}.
                                    Observation status: {gdpForecast.observation_status}.
                                    The source observations are Unclassified
                                    and should not be interpreted as verified actuals.

                                </p>

                            </div>

                        </div>

                    )}


                    {/* SECTION 3: Historical and forecast chart */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <h2 className="text-lg font-semibold text-slate-800">
                            Historical GDP Growth and Benchmark Forecast
                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            Annual real GDP growth (%). The dashed line connects
                            the latest observation to the benchmark forecast.
                        </p>

                        <div className="mt-6 h-80">

                            <ResponsiveContainer
                                width="100%"
                                height="100%"
                            >

                                <LineChart data={combinedChartData}>

                                    <CartesianGrid strokeDasharray="3 3" />

                                    <XAxis
                                        dataKey="year"
                                        type="number"
                                        domain={['dataMin', 'dataMax']}
                                        tickCount={10}
                                    />

                                    <YAxis />

                                    <Tooltip
                                        formatter={(value, name) => {

                                            if (value === null || value === undefined) {
                                                return ['—', name]
                                            }

                                            return [
                                                `${Number(value).toFixed(2)}%`,
                                                name
                                            ]

                                        }}
                                    />

                                    <Line
                                        type="monotone"
                                        dataKey="growth"
                                        stroke="#2563eb"
                                        strokeWidth={2}
                                        dot={false}
                                        connectNulls={false}
                                        name="Historical GDP Growth"
                                    />

                                    <Line
                                        type="linear"
                                        dataKey="forecastGrowth"
                                        stroke="#d97706"
                                        strokeWidth={3}
                                        strokeDasharray="7 5"
                                        dot={{ r: 5 }}
                                        connectNulls={false}
                                        name="Historical Mean Benchmark"
                                    />

                                </LineChart>

                            </ResponsiveContainer>

                        </div>

                        <p className="mt-3 text-xs leading-5 text-slate-500">
                            The orange dashed segment links the last historical
                            observation to the forecast point. It does not
                            represent a monthly or quarterly projected path.
                        </p>

                    </div>


                    {/* SECTION 4: GDP forecasting evaluation */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <div className="flex items-center gap-3">

                            <BrainCircuit
                                size={24}
                                className="text-blue-600"
                            />

                            <div>

                                <h2 className="text-lg font-semibold text-slate-800">
                                    GDP Forecasting Model Evaluation
                                </h2>

                                <p className="mt-1 text-sm text-slate-500">
                                    Historical rolling evaluation: 2011–2024
                                    (14 forecasts)
                                </p>

                            </div>

                        </div>


                        {/* Model evaluation table */}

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


                        {/* MAE and RMSE explanations */}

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
                                    between predicted GDP growth and observed
                                    GDP growth. Lower values indicate better
                                    forecasting accuracy.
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


                        {/* Model evaluation finding */}

                        <div className="mt-6 rounded-lg border border-blue-100 bg-blue-50 p-5">

                            <h3 className="font-semibold text-blue-900">
                                Model Evaluation Finding
                            </h3>

                            <p className="mt-2 text-sm leading-6 text-blue-900">
                                The Historical Mean benchmark achieved the
                                lowest MAE (2.6481) and RMSE (3.4398) among
                                the three evaluated approaches. The more
                                complex regression approaches did not
                                outperform the simple historical average
                                in this evaluation.
                            </p>

                            <p className="mt-3 text-sm leading-6 text-blue-900">
                                The Historical Mean is retained as the
                                preferred benchmark. It should not be
                                interpreted as a production-ready model.
                            </p>

                        </div>


                        <p className="mt-4 text-xs leading-5 text-slate-500">
                            MAE and RMSE are expressed in GDP growth
                            percentage points. Evaluation covers 14 rolling
                            one-step-ahead forecasts from 2011 through 2024.
                            These evaluation results come from a separate
                            historical evaluation sample; the 2026 benchmark
                            forecast uses the full World Bank GDP growth
                            series through 2025. The underlying observations
                            are Unclassified and should not be interpreted
                            as verified actual observations.
                        </p>

                    </div>


                    {/* SECTION 5: Data information */}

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
                                    {gdpData.length}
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
                            Indicator: NY.GDP.MKTP.KD.ZG.
                            Retrieved observations are classified as
                            supplied by the source. Unclassified
                            observations should not be interpreted as
                            verified actuals.
                        </p>

                    </div>

                </>

            )}

        </div>

    )

}


export default GDPAnalysis