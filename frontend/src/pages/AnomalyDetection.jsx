
import { useEffect, useState } from 'react'

import {
    AlertTriangle,
    TrendingUp,
    Activity,
    DollarSign,
    BarChart3,
    Info,
    ShieldCheck,
    Calculator,
    RefreshCw,
} from 'lucide-react'


// STEP 1: Define the indicator information and visual themes.

const anomalyIndicators = [

    {
        key: 'GDP Growth',
        title: 'GDP Growth',
        total: 65,
        icon: TrendingUp,
        description: 'Annual real GDP growth observations',
        theme: {
            card: 'bg-blue-50 border-blue-200',
            icon: 'bg-blue-100 text-blue-700',
            number: 'text-blue-700',
            progress: 'bg-blue-500',
        },
    },

    {
        key: 'Inflation',
        title: 'Inflation',
        total: 61,
        icon: Activity,
        description: 'Annual consumer price inflation observations',
        theme: {
            card: 'bg-rose-50 border-rose-200',
            icon: 'bg-rose-100 text-rose-700',
            number: 'text-rose-700',
            progress: 'bg-rose-500',
        },
    },

    {
        key: 'Official Exchange Rate Annual Percentage Change',
        title: 'Exchange Rate',
        total: 65,
        icon: DollarSign,
        description: 'Annual exchange-rate percentage changes',
        theme: {
            card: 'bg-teal-50 border-teal-200',
            icon: 'bg-teal-100 text-teal-700',
            number: 'text-teal-700',
            progress: 'bg-teal-500',
        },
    },

]


// STEP 2: Define the statistical detection rules.

const detectionRules = [

    {
        name: 'Robust Z-score',
        formula: '0.6745 × (Observation − Median) / MAD',
        threshold: 'Absolute Robust Z-score greater than 3.5',
        explanation:
            'Measures how far an observation is from the median, using the median absolute deviation (MAD) to reduce sensitivity to extreme values.',
        theme: 'border-blue-200 bg-blue-50',
        heading: 'text-blue-800',
        formulaBackground: 'bg-white',
    },

    {
        name: 'Interquartile Range (IQR)',
        formula: 'IQR = Q3 − Q1',
        threshold:
            'Below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR',
        explanation:
            'Uses the middle 50% of historical observations to establish lower and upper statistical boundaries.',
        theme: 'border-purple-200 bg-purple-50',
        heading: 'text-purple-800',
        formulaBackground: 'bg-white',
    },

]


// STEP 3: Define colours for detection method cards.

const methodThemes = {
    'Robust Z-score': {
        card: 'bg-blue-50 border-blue-200',
        number: 'text-blue-700',
        progress: 'bg-blue-500',
    },
    'Interquartile Range (IQR)': {
        card: 'bg-purple-50 border-purple-200',
        number: 'text-purple-700',
        progress: 'bg-purple-500',
    },
    'Combined Detection': {
        card: 'bg-amber-50 border-amber-200',
        number: 'text-amber-700',
        progress: 'bg-amber-500',
    },
}


// STEP 4: Format numerical values.

function formatNumber(value) {

    return Number(value).toLocaleString('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2,
    })

}


// STEP 5: Main anomaly detection component.

function AnomalyDetection() {

    const [anomalies, setAnomalies] = useState([])

    const [loading, setLoading] = useState(true)

    const [error, setError] = useState('')

    const [selectedIndicator, setSelectedIndicator] = useState('All')


    // STEP 6: Retrieve anomaly records from FastAPI.

    useEffect(() => {

        let isMounted = true

        async function fetchAnomalies() {

            try {

                setLoading(true)

                setError('')

                const response = await fetch(
                    '/api/v1/anomaly-detection/'
                )

                if (!response.ok) {

                    throw new Error(
                        `Unable to retrieve anomaly records. HTTP ${response.status}`
                    )

                }

                const data = await response.json()

                if (!isMounted) {
                    return
                }

                setAnomalies(data.anomalies)

            } catch (error) {

                if (isMounted) {

                    setError(error.message)

                }

            } finally {

                if (isMounted) {

                    setLoading(false)

                }

            }

        }

        fetchAnomalies()

        return () => {

            isMounted = false

        }

    }, [])


    // STEP 7: Calculate summary statistics from API records.

    const totalAnomalies = anomalies.length

    const totalObservations = 191

    const robustZScoreAnomalies = anomalies.filter(
        (anomaly) => anomaly.robust_z_anomaly
    ).length

    const iqrAnomalies = anomalies.filter(
        (anomaly) => anomaly.iqr_anomaly
    ).length

    const anomalyPercentage = totalObservations > 0
        ? (totalAnomalies / totalObservations) * 100
        : 0


    // STEP 8: Calculate indicator-level results.

    const indicatorResults = anomalyIndicators.map((indicator) => {

        const indicatorAnomalies = anomalies.filter(
            (anomaly) => anomaly.indicator_name === indicator.key
        )

        return {
            ...indicator,
            count: indicatorAnomalies.length,
            percentage: (
                indicatorAnomalies.length / indicator.total
            ) * 100,
        }

    })


    // STEP 9: Calculate detection method comparison.

    const detectionMethods = [

        {
            name: 'Robust Z-score',
            count: robustZScoreAnomalies,
            description:
                'Observations identified using the Robust Z-score method.',
        },

        {
            name: 'Interquartile Range (IQR)',
            count: iqrAnomalies,
            description:
                'Observations identified using the IQR statistical boundaries.',
        },

        {
            name: 'Combined Detection',
            count: totalAnomalies,
            description:
                'Observations flagged by at least one of the two methods.',
        },

    ]


    // STEP 10: Filter records by selected indicator.

    const filteredAnomalies = selectedIndicator === 'All'
        ? anomalies
        : anomalies.filter(
            (anomaly) => anomaly.indicator_name === selectedIndicator
        )


    // STEP 11: Display loading state.

    if (loading) {

        return (

            <div className="flex min-h-64 items-center justify-center">

                <div className="text-center">

                    <RefreshCw
                        size={30}
                        className="mx-auto animate-spin text-blue-600"
                    />

                    <p className="mt-4 text-sm text-slate-600">
                        Loading economic anomaly records...
                    </p>

                </div>

            </div>

        )

    }


    // STEP 12: Display API error state.

    if (error) {

        return (

            <div className="rounded-xl border border-red-200 bg-red-50 p-6">

                <h2 className="font-semibold text-red-800">
                    Unable to load anomaly detection results
                </h2>

                <p className="mt-2 text-sm text-red-700">
                    {error}
                </p>

                <p className="mt-2 text-sm text-red-700">
                    Check that the FastAPI backend is running and that
                    the frontend API proxy is configured correctly.
                </p>

            </div>

        )

    }


    // STEP 13: Render the dashboard.

    return (

        <div className="space-y-8">

            {/* SECTION 1: Page heading */}

            <div>

                <div className="flex items-center gap-3">

                    <div className="rounded-xl bg-amber-100 p-3">
                        <AlertTriangle
                            size={26}
                            className="text-amber-700"
                        />
                    </div>

                    <h1 className="text-2xl font-bold text-slate-800">
                        Economic Anomaly Detection
                    </h1>

                </div>

                <p className="mt-2 text-sm text-slate-500">
                    Identification of unusual movements in Ghana's
                    key macroeconomic indicators.
                </p>

                <p className="mt-2 text-xs text-slate-500">
                    Data source: World Bank | Observation status: Unclassified
                </p>

            </div>


            {/* SECTION 2: Overall anomaly summary */}

            <div className="grid grid-cols-1 gap-6 md:grid-cols-3">

                <div className="overflow-hidden rounded-xl border border-amber-200 bg-amber-50 p-6 shadow-sm transition hover:shadow-md">

                    <div className="flex items-center justify-between">

                        <p className="text-sm font-medium text-amber-800">
                            Total Flagged Observations
                        </p>

                        <div className="rounded-lg bg-amber-100 p-2">
                            <AlertTriangle
                                size={22}
                                className="text-amber-700"
                            />
                        </div>

                    </div>

                    <h2 className="mt-4 text-4xl font-bold text-amber-700">
                        {totalAnomalies}
                    </h2>

                    <p className="mt-2 text-sm text-amber-800">
                        Combined anomaly detection results
                    </p>

                </div>


                <div className="overflow-hidden rounded-xl border border-blue-200 bg-blue-50 p-6 shadow-sm transition hover:shadow-md">

                    <div className="flex items-center justify-between">

                        <p className="text-sm font-medium text-blue-800">
                            Observations Examined
                        </p>

                        <div className="rounded-lg bg-blue-100 p-2">
                            <BarChart3
                                size={22}
                                className="text-blue-700"
                            />
                        </div>

                    </div>

                    <h2 className="mt-4 text-4xl font-bold text-blue-700">
                        {totalObservations}
                    </h2>

                    <p className="mt-2 text-sm text-blue-800">
                        Across three economic indicators
                    </p>

                </div>


                <div className="overflow-hidden rounded-xl border border-purple-200 bg-purple-50 p-6 shadow-sm transition hover:shadow-md">

                    <div className="flex items-center justify-between">

                        <p className="text-sm font-medium text-purple-800">
                            Percentage Flagged
                        </p>

                        <div className="rounded-lg bg-purple-100 p-2">
                            <Activity
                                size={22}
                                className="text-purple-700"
                            />
                        </div>

                    </div>

                    <h2 className="mt-4 text-4xl font-bold text-purple-700">
                        {anomalyPercentage.toFixed(1)}%
                    </h2>

                    <p className="mt-2 text-sm text-purple-800">
                        Share of observations flagged by the combined method
                    </p>

                </div>

            </div>


            {/* SECTION 3: Indicator-level anomaly results */}

            <div>

                <div className="mb-4 flex items-center gap-3">

                    <div className="rounded-lg bg-blue-100 p-2">
                        <BarChart3
                            size={21}
                            className="text-blue-700"
                        />
                    </div>

                    <h2 className="text-lg font-semibold text-slate-800">
                        Anomalies by Economic Indicator
                    </h2>

                </div>


                <div className="grid grid-cols-1 gap-6 md:grid-cols-2 xl:grid-cols-3">

                    {indicatorResults.map((indicator) => {

                        const Icon = indicator.icon

                        return (

                            <div
                                key={indicator.key}
                                className={`overflow-hidden rounded-xl border p-6 shadow-sm transition hover:shadow-md ${indicator.theme.card}`}
                            >

                                <div className="flex items-center justify-between">

                                    <p className="text-sm font-semibold text-slate-700">
                                        {indicator.title}
                                    </p>

                                    <div className={`rounded-lg p-2 ${indicator.theme.icon}`}>
                                        <Icon size={22} />
                                    </div>

                                </div>


                                <h3 className={`mt-4 text-3xl font-bold ${indicator.theme.number}`}>
                                    {indicator.count}
                                </h3>

                                <p className="mt-1 text-xs text-slate-600">
                                    Flagged observations
                                </p>


                                <div className="mt-5">

                                    <div className="mb-2 flex justify-between text-xs text-slate-600">

                                        <span>
                                            {indicator.count} of {indicator.total}
                                        </span>

                                        <span className="font-semibold">
                                            {indicator.percentage.toFixed(1)}%
                                        </span>

                                    </div>


                                    <div className="h-2 overflow-hidden rounded-full bg-white/80">

                                        <div
                                            className={`h-full rounded-full ${indicator.theme.progress}`}
                                            style={{
                                                width: `${indicator.percentage}%`,
                                            }}
                                        />

                                    </div>

                                </div>


                                <p className="mt-4 text-xs text-slate-600">
                                    {indicator.description}
                                </p>

                            </div>

                        )

                    })}

                </div>

            </div>


            {/* SECTION 4: Detection method comparison */}

            <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-indigo-100 p-2">
                        <Calculator
                            size={21}
                            className="text-indigo-700"
                        />
                    </div>

                    <h2 className="text-lg font-semibold text-slate-800">
                        Anomaly Detection Method Comparison
                    </h2>

                </div>

                <p className="mt-2 text-sm text-slate-500">
                    Number of observations flagged by each statistical method.
                </p>


                <div className="mt-6 grid grid-cols-1 gap-4 md:grid-cols-3">

                    {detectionMethods.map((method) => {

                        const percentage = totalAnomalies > 0
                            ? (method.count / totalAnomalies) * 100
                            : 0

                        const theme = methodThemes[method.name]

                        return (

                            <div
                                key={method.name}
                                className={`rounded-xl border p-5 ${theme.card}`}
                            >

                                <h3 className="text-sm font-semibold text-slate-700">
                                    {method.name}
                                </h3>

                                <p className={`mt-3 text-3xl font-bold ${theme.number}`}>
                                    {method.count}
                                </p>

                                <p className="mt-2 min-h-10 text-xs leading-5 text-slate-600">
                                    {method.description}
                                </p>

                                <div className="mt-4 h-2 overflow-hidden rounded-full bg-white/80">

                                    <div
                                        className={`h-full rounded-full ${theme.progress}`}
                                        style={{
                                            width: `${percentage}%`,
                                        }}
                                    />

                                </div>

                            </div>

                        )

                    })}

                </div>


                <div className="mt-6 rounded-lg border border-sky-200 bg-sky-50 p-4">

                    <div className="flex items-start gap-3">

                        <Info
                            size={20}
                            className="mt-0.5 shrink-0 text-sky-700"
                        />

                        <p className="text-sm leading-6 text-sky-900">
                            Combined detection uses the union of the
                            two methods. An observation is counted once
                            even when both methods identify it.
                            Therefore, the method counts should not be
                            added together.
                        </p>

                    </div>

                </div>

            </div>


            {/* SECTION 5: Actual flagged anomaly records */}

            <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">

                    <div>

                        <h2 className="text-lg font-semibold text-slate-800">
                            Flagged Economic Observations
                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            Actual historical observations identified by
                            the anomaly detection process.
                        </p>

                    </div>


                    <div className="flex flex-col gap-2">

                        <label
                            htmlFor="anomaly-indicator-filter"
                            className="text-xs font-semibold text-slate-600"
                        >
                            Filter by indicator
                        </label>

                        <select
                            id="anomaly-indicator-filter"
                            value={selectedIndicator}
                            onChange={(event) => {
                                setSelectedIndicator(event.target.value)
                            }}
                            className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-700 focus:border-blue-500 focus:outline-none"
                        >

                            <option value="All">
                                All indicators
                            </option>

                            {anomalyIndicators.map((indicator) => (

                                <option
                                    key={indicator.key}
                                    value={indicator.key}
                                >
                                    {indicator.title}
                                </option>

                            ))}

                        </select>

                    </div>

                </div>


                <div className="mt-4 rounded-lg bg-slate-50 px-4 py-3 text-sm text-slate-600">

                    Showing <span className="font-bold text-slate-800">
                        {filteredAnomalies.length}
                    </span> of <span className="font-bold text-slate-800">
                        {totalAnomalies}
                    </span> flagged observations

                </div>


                <div className="mt-5 overflow-x-auto">

                    <table className="w-full min-w-[900px] border-collapse text-left text-sm">

                        <thead>

                            <tr className="border-b border-amber-200 bg-amber-50 text-xs uppercase text-amber-900">

                                <th className="px-4 py-3">
                                    Indicator
                                </th>

                                <th className="px-4 py-3">
                                    Year
                                </th>

                                <th className="px-4 py-3 text-right">
                                    Observed Value
                                </th>

                                <th className="px-4 py-3 text-right">
                                    Robust Z-score
                                </th>

                                <th className="px-4 py-3 text-center">
                                    Robust Z
                                </th>

                                <th className="px-4 py-3 text-center">
                                    IQR
                                </th>

                                <th className="px-4 py-3">
                                    Data Status
                                </th>

                            </tr>

                        </thead>


                        <tbody>

                            {filteredAnomalies.map((anomaly) => {

                                const year = anomaly.period_end.substring(0, 4)

                                const isExchangeRate = (
                                    anomaly.indicator_code === 'PA.NUS.FCRF'
                                )

                                const unit = '%'

                                return (

                                    <tr
                                        key={anomaly.id}
                                        className="border-b border-slate-100 transition hover:bg-amber-50/50"
                                    >

                                        <td className="px-4 py-4 font-medium text-slate-800">
                                            {isExchangeRate
                                                ? 'Exchange Rate'
                                                : anomaly.indicator_name}
                                        </td>


                                        <td className="px-4 py-4 text-slate-700">
                                            {year}
                                        </td>


                                        <td className="px-4 py-4 text-right font-semibold text-slate-800">
                                            {formatNumber(anomaly.value)}
                                            {unit}
                                        </td>


                                        <td className="px-4 py-4 text-right text-slate-700">
                                            {formatNumber(anomaly.robust_z_score)}
                                        </td>


                                        <td className="px-4 py-4 text-center">

                                            {anomaly.robust_z_anomaly ? (

                                                <span className="rounded-full bg-amber-100 px-2 py-1 text-xs font-semibold text-amber-800">
                                                    Flagged
                                                </span>

                                            ) : (

                                                <span className="rounded-full bg-slate-100 px-2 py-1 text-xs text-slate-600">
                                                    Not flagged
                                                </span>

                                            )}

                                        </td>


                                        <td className="px-4 py-4 text-center">

                                            {anomaly.iqr_anomaly ? (

                                                <span className="rounded-full bg-purple-100 px-2 py-1 text-xs font-semibold text-purple-800">
                                                    Flagged
                                                </span>

                                            ) : (

                                                <span className="rounded-full bg-slate-100 px-2 py-1 text-xs text-slate-600">
                                                    Not flagged
                                                </span>

                                            )}

                                        </td>


                                        <td className="px-4 py-4 text-xs text-slate-500">
                                            {anomaly.observation_status}
                                        </td>

                                    </tr>

                                )

                            })}

                            {filteredAnomalies.length === 0 && (

                                <tr>

                                    <td
                                        colSpan="7"
                                        className="px-4 py-8 text-center text-slate-500"
                                    >
                                        No flagged observations for this indicator.
                                    </td>

                                </tr>

                            )}

                        </tbody>

                    </table>

                </div>


                <p className="mt-4 text-xs leading-5 text-slate-500">
                    GDP growth and inflation values are annual percentages.
                    Exchange-rate values represent annual percentage changes
                    in the official exchange rate, not the GHS/USD exchange-rate level.
                </p>

            </div>


            {/* SECTION 6: Statistical methodology */}

            <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-purple-100 p-2">
                        <Calculator
                            size={21}
                            className="text-purple-700"
                        />
                    </div>

                    <h2 className="text-lg font-semibold text-slate-800">
                        Statistical Detection Methodology
                    </h2>

                </div>


                <p className="mt-2 text-sm text-slate-500">
                    The Python analysis uses two complementary statistical techniques.
                </p>


                <div className="mt-6 grid grid-cols-1 gap-5 lg:grid-cols-2">

                    {detectionRules.map((rule) => (

                        <div
                            key={rule.name}
                            className={`rounded-xl border p-5 ${rule.theme}`}
                        >

                            <h3 className={`font-semibold ${rule.heading}`}>
                                {rule.name}
                            </h3>

                            <div className={`mt-3 rounded-lg p-3 ${rule.formulaBackground}`}>

                                <p className="text-xs font-semibold text-slate-500">
                                    FORMULA
                                </p>

                                <p className="mt-2 text-sm font-medium text-slate-800">
                                    {rule.formula}
                                </p>

                            </div>


                            <p className="mt-3 text-sm leading-6 text-slate-600">
                                <span className="font-semibold text-slate-800">
                                    Detection threshold:
                                </span>
                                {' '}
                                {rule.threshold}
                            </p>


                            <p className="mt-2 text-sm leading-6 text-slate-600">
                                {rule.explanation}
                            </p>

                        </div>

                    ))}

                </div>

            </div>


            {/* SECTION 7: Main analytical finding */}

            <div className="rounded-xl border border-amber-200 bg-amber-50 p-6 shadow-sm">

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-amber-100 p-2">
                        <ShieldCheck
                            size={22}
                            className="text-amber-700"
                        />
                    </div>

                    <h2 className="text-lg font-semibold text-amber-900">
                        Main Analytical Finding
                    </h2>

                </div>


                <p className="mt-3 text-sm leading-6 text-amber-900">

                    The combined anomaly detection process identified
                    {` ${totalAnomalies} `}unusual observations across
                    the three indicators. The IQR method flagged
                    {` ${iqrAnomalies} `}, while the Robust Z-score
                    method identified {robustZScoreAnomalies}.

                </p>


                <p className="mt-3 text-sm leading-6 text-amber-900">

                    The IQR method produced
                    {` ${iqrAnomalies - robustZScoreAnomalies} `}
                    more flags than the Robust Z-score method.
                    This difference illustrates how alternative statistical
                    measures can identify unusual movements differently.

                </p>

            </div>


            {/* SECTION 8: Interpretation and limitations */}

            <div className="rounded-xl border border-indigo-200 bg-indigo-50 p-6 shadow-sm">

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-indigo-100 p-2">
                        <Info
                            size={22}
                            className="text-indigo-700"
                        />
                    </div>

                    <h2 className="text-lg font-semibold text-indigo-900">
                        Interpretation and Limitations
                    </h2>

                </div>


                <p className="mt-3 text-sm leading-6 text-indigo-900">

                    An anomaly indicates an observation that is unusual
                    relative to the historical distribution. It does not
                    automatically indicate an economic crisis, data error
                    or economic policy failure.

                </p>


                <p className="mt-3 text-sm leading-6 text-indigo-900">

                    The underlying World Bank observations used for these
                    three indicators are classified as Unclassified.
                    They should not be presented as verified Actual observations.

                </p>


                <p className="mt-3 text-sm leading-6 text-indigo-900">

                    The statistical thresholds are exploratory detection
                    rules. They do not establish the economic significance
                    or cause of an unusual movement.

                </p>


                <p className="mt-3 text-sm leading-6 text-indigo-900">

                    This is a retrospective analysis of historical
                    observations, not a real-time anomaly detection
                    or economic early-warning system.

                </p>

            </div>

        </div>

    )

}


export default AnomalyDetection
