

import { useEffect, useState } from 'react'

import {
    Activity,
    BrainCircuit,
    Target,
    AlertTriangle,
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


// STEP 1: Retrieve historical inflation observations from the API

async function fetchInflationData() {

    const parameters = new URLSearchParams({
        indicator_code: 'FP.CPI.TOTL.ZG',
        source_name: 'World Bank',
        limit: '500',
        offset: '0',
    })

    const response = await fetch(
        `/api/v1/observations/dashboard?${parameters.toString()}`
    )

    if (!response.ok) {
        throw new Error('Unable to retrieve inflation observations')
    }

    const observations = await response.json()

    return observations
}


// STEP 2: Retrieve the inflation benchmark forecast

async function fetchInflationForecast() {

    const response = await fetch(
        '/api/v1/inflation-forecast/'
    )

    if (!response.ok) {
        throw new Error('Unable to retrieve the inflation forecast')
    }

    const forecast = await response.json()

    return forecast
}


// STEP 3: Prepare historical inflation observations for the chart

function prepareInflationChartData(observations) {

    const chartData = observations.map((observation) => {

        const year = new Date(
            `${observation.period_end}T00:00:00`
        ).getFullYear()

        return {
            year: year,
            inflation: Number(observation.value),
            forecastInflation: null,
            status: observation.observation_status,
        }

    })

    chartData.sort((first, second) => {
        return first.year - second.year
    })

    return chartData
}


// STEP 4: Combine historical observations and forecast

function prepareInflationForecastChartData(
    historicalData,
    forecast
) {

    const chartData = historicalData.map((observation) => ({
        ...observation,
        forecastInflation: null,
    }))

    if (chartData.length === 0) {
        return chartData
    }

    const latestObservation = chartData[chartData.length - 1]

    // Connect the forecast line to the latest historical value.

    latestObservation.forecastInflation =
        latestObservation.inflation

    // Add the next year's benchmark forecast.

    chartData.push({

        year: forecast.forecast_year,

        inflation: null,

        forecastInflation: forecast.predicted_inflation,

        status: 'Benchmark Forecast',

    })

    return chartData
}


// STEP 5: Store the completed inflation forecasting evaluation

const forecastingResults = [

    {
        model: 'Naive Inflation',
        mae: 5.0605,
        rmse: 7.7024,
        best: true,
    },

    {
        model: 'Linear Regression',
        mae: 10.0541,
        rmse: 10.3258,
        best: false,
    },

    {
        model: 'Historical Mean',
        mae: 14.7841,
        rmse: 15.7074,
        best: false,
    },

]


// STEP 6: Inflation Analysis page component

function InflationAnalysis() {

    const [inflationData, setInflationData] = useState([])

    const [inflationForecast, setInflationForecast] = useState(null)

    const [loading, setLoading] = useState(true)

    const [error, setError] = useState('')


    // STEP 7: Load historical data and forecast when the page opens

    useEffect(() => {

        async function loadInflationData() {

            try {

                setLoading(true)
                setError('')

                const observations = await fetchInflationData()

                const forecast = await fetchInflationForecast()

                const chartData = prepareInflationChartData(
                    observations
                )

                setInflationData(chartData)

                setInflationForecast(forecast)

            } catch (error) {

                setError(error.message)

            } finally {

                setLoading(false)

            }

        }

        loadInflationData()

    }, [])


    // STEP 8: Identify the latest inflation observation

    const latestInflation = inflationData.length > 0
        ? inflationData[inflationData.length - 1]
        : null


    // STEP 9: Prepare the combined historical and forecast chart

    const combinedChartData = inflationForecast
        ? prepareInflationForecastChartData(
            inflationData,
            inflationForecast
        )
        : inflationData


    // STEP 10: Display the Inflation Analysis page

    return (

        <div className="space-y-8">

            {/* Page heading */}

            <div>

                <div className="flex items-center gap-3">

                    <Activity
                        size={28}
                        className="text-blue-600"
                    />

                    <h1 className="text-2xl font-bold text-slate-800">
                        Inflation Analysis
                    </h1>

                </div>

                <p className="mt-2 text-sm text-slate-500">
                    Historical analysis, forecasting evaluation and
                    benchmark forecast of Ghana's annual consumer
                    price inflation.
                </p>

            </div>


            {loading && (

                <p className="text-sm text-blue-600">
                    Retrieving inflation observations and forecast...
                </p>

            )}


            {error && (

                <p className="text-sm text-red-600">
                    {error}
                </p>

            )}


            {!loading && !error && (

                <>

                    {/* SECTION 1: Latest inflation observation */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <p className="text-sm text-slate-500">
                            Latest Inflation Rate
                        </p>

                        <h2 className="mt-3 text-3xl font-bold text-slate-800">

                            {latestInflation
                                ? `${latestInflation.inflation.toFixed(4)}%`
                                : '—'
                            }

                        </h2>

                        <p className="mt-2 text-xs text-slate-500">

                            {latestInflation
                                ? `Reporting year: ${latestInflation.year} | Status: ${latestInflation.status}`
                                : 'No observation available'
                            }

                        </p>

                    </div>


                    {/* SECTION 2: Inflation benchmark forecast */}

                    {inflationForecast && (

                        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                            <div className="flex items-center gap-3">

                                <Sparkles
                                    size={24}
                                    className="text-orange-600"
                                />

                                <div>

                                    <h2 className="text-lg font-semibold text-slate-800">
                                        Inflation Benchmark Forecast
                                    </h2>

                                    <p className="mt-1 text-sm text-slate-500">
                                        Forecast for {inflationForecast.forecast_year}
                                    </p>

                                </div>

                            </div>


                            <div className="mt-5 grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">

                                <div className="rounded-lg bg-orange-50 p-5">

                                    <p className="text-sm text-slate-600">
                                        Predicted Inflation
                                    </p>

                                    <h3 className="mt-2 text-3xl font-bold text-orange-700">

                                        {Number(
                                            inflationForecast.predicted_inflation
                                        ).toFixed(4)}%

                                    </h3>

                                    <p className="mt-2 text-xs text-orange-700">
                                        Experimental benchmark
                                    </p>

                                </div>


                                <div className="rounded-lg bg-slate-50 p-5">

                                    <p className="text-sm text-slate-500">
                                        Benchmark Model
                                    </p>

                                    <h3 className="mt-2 text-xl font-bold text-slate-800">
                                        {inflationForecast.model}
                                    </h3>

                                    <p className="mt-2 text-xs text-slate-500">
                                        Previous year's inflation rate
                                    </p>

                                </div>


                                <div className="rounded-lg bg-slate-50 p-5">

                                    <p className="text-sm text-slate-500">
                                        Training Period
                                    </p>

                                    <h3 className="mt-2 text-xl font-bold text-slate-800">

                                        {inflationForecast.training_start_year}
                                        –
                                        {inflationForecast.training_end_year}

                                    </h3>

                                    <p className="mt-2 text-xs text-slate-500">

                                        {inflationForecast.training_observations}
                                        {' '}observations

                                    </p>

                                </div>

                            </div>


                            <div className="mt-6 rounded-lg border border-slate-200 p-5">

                                <h3 className="font-semibold text-slate-800">
                                    Forecast Interpretation
                                </h3>

                                <p className="mt-2 text-sm leading-6 text-slate-600">

                                    The Naive Inflation benchmark uses the
                                    latest available World Bank inflation
                                    observation from {inflationForecast.training_end_year}
                                    {' '}as the estimate for {inflationForecast.forecast_year}.
                                    The resulting benchmark estimate is
                                    {' '}
                                    {Number(
                                        inflationForecast.predicted_inflation
                                    ).toFixed(4)}%.

                                </p>

                                <p className="mt-3 text-sm leading-6 text-slate-600">

                                    This approach assumes that inflation
                                    remains at its previous year's rate.
                                    It does not explicitly account for
                                    monetary policy, exchange-rate changes,
                                    food prices, energy prices or other
                                    economic shocks.

                                </p>

                            </div>


                            <p className="mt-4 text-xs leading-5 text-slate-500">

                                Source: {inflationForecast.source}.
                                Observation status: {inflationForecast.observation_status}.
                                The underlying observations are Unclassified
                                and should not be interpreted as verified actuals.
                                This is an experimental benchmark, not an
                                official or production-ready forecast.

                            </p>

                        </div>

                    )}


                    {/* SECTION 3: Historical inflation and forecast chart */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <h2 className="text-lg font-semibold text-slate-800">
                            Historical Inflation and Benchmark Forecast
                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            Annual consumer price inflation (%).
                            The dashed line connects the latest observation
                            to the benchmark forecast.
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
                                        tick={{ fontSize: 12 }}
                                    />

                                    <YAxis />

                                    <Tooltip
                                        formatter={(value, name) => [
                                            `${Number(value).toFixed(4)}%`,
                                            name
                                        ]}
                                        labelFormatter={(year) => `Year: ${year}`}
                                    />

                                    <Line
                                        type="monotone"
                                        dataKey="inflation"
                                        stroke="#dc2626"
                                        strokeWidth={2}
                                        dot={false}
                                        name="Historical Inflation"
                                        connectNulls={false}
                                    />

                                    <Line
                                        type="linear"
                                        dataKey="forecastInflation"
                                        stroke="#ea580c"
                                        strokeWidth={3}
                                        strokeDasharray="7 5"
                                        dot={{ r: 5 }}
                                        name="Benchmark Forecast"
                                        connectNulls={false}
                                    />

                                </LineChart>

                            </ResponsiveContainer>

                        </div>


                        <p className="mt-4 text-xs leading-5 text-slate-500">

                            The orange dashed segment links the latest
                            historical observation to the next year's
                            benchmark forecast. It does not represent a
                            monthly or quarterly projected path.

                        </p>

                    </div>


                    {/* SECTION 4: Inflation forecasting evaluation */}

                    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                        <div className="flex items-center gap-3">

                            <BrainCircuit
                                size={24}
                                className="text-blue-600"
                            />

                            <div>

                                <h2 className="text-lg font-semibold text-slate-800">
                                    Inflation Forecasting Model Evaluation
                                </h2>

                                <p className="mt-1 text-sm text-slate-500">
                                    Historical expanding-window evaluation:
                                    2011–2025 (15 forecasts)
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


                        {/* Explanation of evaluation metrics */}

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
                                    between predicted inflation and observed
                                    inflation. Lower values indicate better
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


                        {/* Model evaluation conclusion */}

                        <div className="mt-6 rounded-lg border border-blue-100 bg-blue-50 p-5">

                            <h3 className="font-semibold text-blue-900">
                                Model Evaluation Finding
                            </h3>

                            <p className="mt-2 text-sm leading-6 text-blue-900">

                                The Naive Inflation benchmark achieved
                                the lowest MAE (5.0605) and RMSE (7.7024)
                                among the three evaluated approaches.

                                This approach uses the previous year's
                                inflation rate as the forecast for the
                                next year.

                            </p>

                            <p className="mt-3 text-sm leading-6 text-blue-900">

                                Linear Regression and Historical Mean
                                performed less accurately in this
                                evaluation. The Naive Inflation approach
                                is therefore retained as the preferred
                                benchmark, not as a production-ready
                                forecasting model.

                            </p>

                        </div>


                        {/* Inflation shock analysis */}

                        <div className="mt-6 rounded-lg border border-amber-200 bg-amber-50 p-5">

                            <div className="flex items-center gap-2">

                                <AlertTriangle
                                    size={20}
                                    className="text-amber-700"
                                />

                                <h3 className="font-semibold text-amber-900">
                                    Inflation Shock Sensitivity
                                </h3>

                            </div>

                            <p className="mt-3 text-sm leading-6 text-amber-900">

                                Forecast accuracy deteriorated during
                                years of large inflation changes.

                                Across the five evaluation years with
                                inflation changes of at least 5 percentage
                                points, the Naive Inflation benchmark
                                recorded an MAE of 11.4242, compared with
                                1.8787 during the other evaluation years.

                            </p>

                            <p className="mt-3 text-sm leading-6 text-amber-900">

                                This suggests that simply carrying forward
                                the previous year's inflation rate may
                                be inadequate during major inflation
                                shocks.

                            </p>

                        </div>


                        <p className="mt-4 text-xs leading-5 text-slate-500">

                            MAE and RMSE are expressed in inflation
                            percentage points. Evaluation covers 15
                            expanding-window one-step-ahead forecasts
                            from 2011 through 2025. These historical
                            evaluation results are separate from the
                            next-year benchmark calculation. The
                            underlying World Bank observations are
                            Unclassified and should not be interpreted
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
                                    {inflationForecast.source}
                                </p>

                            </div>


                            <div>

                                <p className="text-xs text-slate-500">
                                    Observations Retrieved
                                </p>

                                <p className="mt-1 font-medium text-slate-800">
                                    {inflationData.length}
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

                            Indicator: FP.CPI.TOTL.ZG.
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


export default InflationAnalysis
