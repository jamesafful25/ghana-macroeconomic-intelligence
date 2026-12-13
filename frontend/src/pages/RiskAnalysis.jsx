
import { useEffect, useState } from 'react'

import {
    ShieldAlert,
    TrendingUp,
    Activity,
    DollarSign,
    AlertTriangle,
    BarChart3,
    Info,
    RefreshCw,
} from 'lucide-react'


// STEP 1: Define visual properties for each risk level.

const riskStyles = {
    High: {
        color: 'bg-red-500',
        textColor: 'text-red-700',
        badgeColor: 'bg-red-100 text-red-700',
        background: 'bg-red-50',
        border: 'border-red-200',
        iconBackground: 'bg-red-100',
    },

    Moderate: {
        color: 'bg-amber-500',
        textColor: 'text-amber-700',
        badgeColor: 'bg-amber-100 text-amber-700',
        background: 'bg-amber-50',
        border: 'border-amber-200',
        iconBackground: 'bg-amber-100',
    },

    Low: {
        color: 'bg-green-500',
        textColor: 'text-green-700',
        badgeColor: 'bg-green-100 text-green-700',
        background: 'bg-emerald-50',
        border: 'border-emerald-200',
        iconBackground: 'bg-emerald-100',
    },
}


// STEP 2: Define indicator descriptions and icons.

const indicatorDetails = {
    'GDP Growth': {
        title: 'GDP Growth Risk',
        description: 'Real annual GDP growth',
        icon: TrendingUp,
    },

    'Inflation': {
        title: 'Inflation Risk',
        description: 'Annual consumer price inflation',
        icon: Activity,
    },

    'Official Exchange Rate Annual Percentage Change': {
        title: 'Exchange Rate Risk',
        description: 'Annual exchange-rate change',
        icon: DollarSign,
    },
}


// STEP 3: Define risk classification thresholds.

const riskThresholds = [
    {
        indicator: 'GDP Growth',
        high: 'Below 0%',
        moderate: '0% to below 3%',
        low: '3% or higher',
    },

    {
        indicator: 'Inflation',
        high: '20% or higher',
        moderate: '10% to below 20%',
        low: 'Below 10%',
    },

    {
        indicator: 'Exchange-rate change',
        high: '20% or higher',
        moderate: '10% to below 20%',
        low: 'Below 10%',
    },
]


// STEP 4: Define reusable section styling.

const sectionStyle =
    'rounded-2xl border border-slate-200 bg-white p-6 shadow-sm'


// STEP 5: Create the Risk Analysis page component.

function RiskAnalysis() {

    const [riskData, setRiskData] = useState(null)

    const [loading, setLoading] = useState(true)

    const [error, setError] = useState('')


    // STEP 6: Retrieve risk assessment data from FastAPI.

    useEffect(() => {

        async function fetchRiskAnalysis() {

            try {

                setLoading(true)

                setError('')

                const response = await fetch(
                    '/api/v1/risk-analysis/'
                )

                if (!response.ok) {

                    throw new Error(
                        `Unable to retrieve risk analysis. HTTP ${response.status}`
                    )

                }

                const data = await response.json()

                setRiskData(data)

            } catch (requestError) {

                setError(requestError.message)

            } finally {

                setLoading(false)

            }

        }

        fetchRiskAnalysis()

    }, [])


    // STEP 7: Display loading state.

    if (loading) {

        return (

            <div className="flex min-h-64 items-center justify-center">

                <div className="flex items-center gap-3 text-slate-600">

                    <RefreshCw
                        size={22}
                        className="animate-spin"
                    />

                    <p>
                        Loading economic risk analysis...
                    </p>

                </div>

            </div>

        )

    }


    // STEP 8: Display API errors.

    if (error) {

        return (

            <div className="rounded-xl border border-red-200 bg-red-50 p-6">

                <div className="flex items-center gap-3">

                    <AlertTriangle
                        size={24}
                        className="text-red-600"
                    />

                    <h2 className="font-semibold text-red-800">
                        Unable to Load Risk Analysis
                    </h2>

                </div>

                <p className="mt-3 text-sm text-red-700">
                    {error}
                </p>

                <p className="mt-2 text-sm text-red-700">
                    Check that the FastAPI backend is running and
                    the API endpoint is accessible.
                </p>

            </div>

        )

    }


    // STEP 9: Extract API response data.

    const totalObservations = riskData.total_observations

    const totalAnomalies = riskData.total_anomalies

    const riskSummary = riskData.risk_summary

    const indicatorSummary = riskData.indicator_summary

    const latestAssessments = riskData.latest_assessments

    const anomalySummary = riskData.anomaly_summary


    // STEP 10: Define anomaly detection methodology results.

    const robustZScoreAnomalies = 14

    const iqrAnomalies = 16


    // STEP 11: Display the dashboard.

    return (

        <div className="space-y-8">

            {/* PAGE HEADING */}

            <div className="rounded-2xl border border-blue-200 bg-gradient-to-r from-blue-50 to-indigo-50 p-6">

                <div className="flex items-center gap-3">

                    <div className="rounded-xl bg-blue-100 p-3 text-blue-700">

                        <ShieldAlert size={28} />

                    </div>

                    <div>

                        <h1 className="text-2xl font-bold text-slate-800">
                            Economic Risk Analysis
                        </h1>

                        <p className="mt-2 text-sm text-slate-600">
                            Assessment of Ghana's GDP growth, inflation,
                            exchange-rate risks and historical economic anomalies.
                        </p>

                    </div>

                </div>

            </div>


            {/* SECTION 1: Latest indicator risk assessments */}

            <section>

                <h2 className="mb-4 text-lg font-semibold text-slate-800">
                    Latest Risk Assessments
                </h2>

                <div className="grid grid-cols-1 gap-6 md:grid-cols-2 xl:grid-cols-3">

                    {latestAssessments.map((indicator) => {

                        const details = indicatorDetails[indicator.indicator]

                        const Icon = details
                            ? details.icon
                            : Activity

                        const riskLabel = indicator.risk.replace(
                            ' Risk',
                            ''
                        )

                        const style = riskStyles[riskLabel] || riskStyles.Low

                        return (

                            <div
                                key={indicator.indicator}
                                className={`
                                    rounded-2xl
                                    border
                                    ${style.border}
                                    ${style.background}
                                    p-6
                                    shadow-sm
                                    transition-all
                                    duration-200
                                    hover:-translate-y-1
                                    hover:shadow-md
                                `}
                            >

                                <div className="flex items-center justify-between">

                                    <p className="text-sm font-semibold text-slate-700">
                                        {details
                                            ? details.title
                                            : indicator.indicator}
                                    </p>

                                    <div className={`rounded-lg p-2 ${style.iconBackground}`}>

                                        <Icon
                                            size={22}
                                            className={style.textColor}
                                        />

                                    </div>

                                </div>


                                <h3 className={`mt-5 text-3xl font-bold ${style.textColor}`}>
                                    {Number(indicator.value).toFixed(4)}%
                                </h3>


                                <p className="mt-2 text-xs text-slate-600">
                                    {details
                                        ? details.description
                                        : 'Annual economic indicator'}
                                </p>


                                <div className="mt-5 flex items-center justify-between gap-2">

                                    <span className="text-xs text-slate-600">
                                        Reporting year: {indicator.year}
                                    </span>

                                    <span className={`rounded-full px-3 py-1 text-xs font-semibold ${style.badgeColor}`}>
                                        {riskLabel} Risk
                                    </span>

                                </div>


                                <div className={`mt-4 border-t ${style.border} pt-3`}>

                                    <p className="text-xs text-slate-600">
                                        Source: {indicator.source_name}
                                    </p>

                                    <p className="mt-1 text-xs text-slate-600">
                                        Observation status: {indicator.observation_status}
                                    </p>

                                </div>

                            </div>

                        )

                    })}

                </div>

            </section>


            {/* SECTION 2: Historical risk classification */}

            <section className={sectionStyle}>

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-indigo-100 p-2 text-indigo-700">

                        <BarChart3 size={23} />

                    </div>

                    <div>

                        <h2 className="text-lg font-semibold text-slate-800">
                            Historical Risk Classification Summary
                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            Classification counts across the three economic indicators.
                        </p>

                    </div>

                </div>


                {/* Coloured risk summary cards */}

                <div className="mt-6 grid grid-cols-1 gap-4 md:grid-cols-3">

                    {riskSummary.map((item) => {

                        const style = riskStyles[item.level]

                        const percentage = (
                            item.count / totalObservations
                        ) * 100

                        return (

                            <div
                                key={item.level}
                                className={`rounded-xl border ${style.border} ${style.background} p-5`}
                            >

                                <p className={`text-sm font-semibold ${style.textColor}`}>
                                    {item.level} Risk
                                </p>

                                <p className={`mt-2 text-3xl font-bold ${style.textColor}`}>
                                    {item.count}
                                </p>

                                <p className="mt-1 text-xs text-slate-600">
                                    {percentage.toFixed(1)}% of assessed observations
                                </p>

                            </div>

                        )

                    })}

                </div>


                {/* Historical distribution bars */}

                <div className="mt-7 space-y-6">

                    {riskSummary.map((item) => {

                        const percentage = (
                            item.count / totalObservations
                        ) * 100

                        const style = riskStyles[item.level]

                        return (

                            <div key={item.level}>

                                <div className="mb-2 flex items-center justify-between">

                                    <span className={`text-sm font-semibold ${style.textColor}`}>
                                        {item.level} Risk
                                    </span>

                                    <span className="text-sm text-slate-600">
                                        {item.count} observations ({percentage.toFixed(1)}%)
                                    </span>

                                </div>

                                <div className="h-3 overflow-hidden rounded-full bg-slate-100">

                                    <div
                                        className={`h-full rounded-full ${style.color}`}
                                        style={{
                                            width: `${percentage}%`,
                                        }}
                                    />

                                </div>

                            </div>

                        )

                    })}

                </div>


                <div className="mt-6 border-t border-slate-200 pt-5">

                    <p className="text-sm font-semibold text-slate-800">
                        Total observations assessed: {totalObservations}
                    </p>

                    <p className="mt-1 text-xs text-slate-500">
                        {indicatorSummary.map((item) => (
                            `${item.indicator}: ${item.observations}`
                        )).join(' | ')}
                    </p>

                </div>

            </section>


            {/* SECTION 3: Anomaly detection results */}

            <section className={sectionStyle}>

                <div className="flex items-center gap-3">

                    <div className="rounded-xl bg-orange-100 p-3 text-orange-700">

                        <AlertTriangle size={24} />

                    </div>

                    <div>

                        <h2 className="text-lg font-semibold text-slate-800">
                            Economic Anomaly Detection
                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            Statistical anomalies identified in historical observations.
                        </p>

                    </div>

                </div>


                {/* Anomaly summary cards */}

                <div className="mt-6 grid grid-cols-1 gap-4 md:grid-cols-3">

                    <div className="rounded-xl border border-orange-200 bg-orange-50 p-5">

                        <p className="text-sm font-medium text-orange-800">
                            Total Anomalies
                        </p>

                        <p className="mt-2 text-3xl font-bold text-orange-900">
                            {totalAnomalies}
                        </p>

                    </div>


                    <div className="rounded-xl border border-purple-200 bg-purple-50 p-5">

                        <p className="text-sm font-medium text-purple-800">
                            Robust Z-Score Flags
                        </p>

                        <p className="mt-2 text-3xl font-bold text-purple-900">
                            {robustZScoreAnomalies}
                        </p>

                    </div>


                    <div className="rounded-xl border border-amber-200 bg-amber-50 p-5">

                        <p className="text-sm font-medium text-amber-800">
                            IQR Flags
                        </p>

                        <p className="mt-2 text-3xl font-bold text-amber-900">
                            {iqrAnomalies}
                        </p>

                    </div>

                </div>


                {/* Anomalies by indicator */}

                <div className="mt-6 overflow-x-auto rounded-xl border border-slate-200">

                    <table className="w-full text-left text-sm">

                        <thead className="border-b border-slate-200 bg-indigo-50">

                            <tr>

                                <th className="px-4 py-3 font-semibold text-indigo-900">
                                    Indicator
                                </th>

                                <th className="px-4 py-3 font-semibold text-indigo-900">
                                    Observations
                                </th>

                                <th className="px-4 py-3 font-semibold text-indigo-900">
                                    Anomalies Detected
                                </th>

                            </tr>

                        </thead>

                        <tbody>

                            {anomalySummary.map((result) => {

                                const displayName = (
                                    result.indicator ===
                                    'Official Exchange Rate Annual Percentage Change'
                                )
                                    ? 'Exchange-rate change'
                                    : result.indicator

                                return (

                                    <tr
                                        key={result.indicator}
                                        className="border-b border-slate-100 transition-colors hover:bg-orange-50"
                                    >

                                        <td className="px-4 py-4 font-medium text-slate-800">
                                            {displayName}
                                        </td>

                                        <td className="px-4 py-4 text-slate-700">
                                            {result.observations}
                                        </td>

                                        <td className="px-4 py-4">

                                            <span className="rounded-full bg-orange-100 px-3 py-1 font-semibold text-orange-800">
                                                {result.anomalies}
                                            </span>

                                        </td>

                                    </tr>

                                )

                            })}

                        </tbody>

                    </table>

                </div>


                <div className="mt-5 rounded-xl border border-amber-200 bg-amber-50 p-5">

                    <p className="text-sm leading-6 text-amber-900">

                        The combined anomaly detection process identified
                        {` ${totalAnomalies} `}observations. The IQR method
                        flagged all {iqrAnomalies}, while the Robust Z-Score
                        method identified {robustZScoreAnomalies}.

                        The additional two observations were identified
                        by the IQR method.

                    </p>

                    <p className="mt-3 text-sm leading-6 text-amber-900">

                        An anomaly is a statistically unusual observation.
                        It does not automatically mean that an economic
                        crisis occurred or that the underlying data is incorrect.

                    </p>

                </div>

            </section>


            {/* SECTION 4: Risk classification thresholds */}

            <section className={sectionStyle}>

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-blue-100 p-2 text-blue-700">

                        <BarChart3 size={22} />

                    </div>

                    <div>

                        <h2 className="text-lg font-semibold text-slate-800">
                            Risk Classification Thresholds
                        </h2>

                        <p className="mt-1 text-sm text-slate-500">
                            Project-defined thresholds used in the exploratory assessment.
                        </p>

                    </div>

                </div>


                <div className="mt-6 overflow-x-auto rounded-xl border border-slate-200">

                    <table className="w-full text-left text-sm">

                        <thead className="border-b border-slate-200 bg-blue-50">

                            <tr>

                                <th className="px-4 py-3 font-semibold text-blue-900">
                                    Indicator
                                </th>

                                <th className="bg-red-50 px-4 py-3 font-semibold text-red-800">
                                    High Risk
                                </th>

                                <th className="bg-amber-50 px-4 py-3 font-semibold text-amber-800">
                                    Moderate Risk
                                </th>

                                <th className="bg-green-50 px-4 py-3 font-semibold text-green-800">
                                    Low Risk
                                </th>

                            </tr>

                        </thead>

                        <tbody>

                            {riskThresholds.map((threshold) => (

                                <tr
                                    key={threshold.indicator}
                                    className="border-b border-slate-100 hover:bg-slate-50"
                                >

                                    <td className="px-4 py-4 font-medium text-slate-800">
                                        {threshold.indicator}
                                    </td>

                                    <td className="px-4 py-4 text-red-700">
                                        {threshold.high}
                                    </td>

                                    <td className="px-4 py-4 text-amber-700">
                                        {threshold.moderate}
                                    </td>

                                    <td className="px-4 py-4 text-green-700">
                                        {threshold.low}
                                    </td>

                                </tr>

                            ))}

                        </tbody>

                    </table>

                </div>


                <div className="mt-5 flex items-start gap-3 rounded-xl border border-blue-200 bg-blue-50 p-4">

                    <Info
                        size={20}
                        className="mt-0.5 shrink-0 text-blue-700"
                    />

                    <p className="text-sm leading-6 text-blue-900">

                        Exchange-rate thresholds classify positive annual
                        changes as depreciation. Negative changes represent
                        appreciation and are classified as Low under this
                        simple rule. This does not necessarily mean that
                        appreciation is economically beneficial in every context.

                    </p>

                </div>

            </section>


            {/* SECTION 5: Methodology and limitations */}

            <section className="rounded-2xl border border-amber-200 bg-gradient-to-r from-amber-50 to-orange-50 p-6">

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-amber-100 p-2 text-amber-700">

                        <Info size={22} />

                    </div>

                    <h2 className="text-lg font-semibold text-amber-950">
                        Risk Assessment Methodology and Limitations
                    </h2>

                </div>

                <p className="mt-4 text-sm leading-6 text-amber-950">

                    Risk classifications use provisional indicator-specific
                    thresholds established for this project. They are
                    exploratory analytical classifications, not official
                    Bank of Ghana crisis thresholds or an approved
                    national risk index.

                </p>

                <p className="mt-3 text-sm leading-6 text-amber-950">

                    The latest observations are classified as Unclassified.
                    Consequently, these assessments should not be treated
                    as verified official outcomes.

                </p>

                <p className="mt-3 text-sm leading-6 text-amber-950">

                    The risk classifications are separate indicator-level
                    assessments. The {totalObservations} observations do not
                    represent {totalObservations} independent national
                    economic crises or a single composite national risk score.

                </p>

                <p className="mt-3 text-sm leading-6 text-amber-950">

                    Anomaly detection uses historical statistical
                    distributions. It is a retrospective analytical
                    exercise, not a real-time early-warning system.

                </p>

            </section>

        </div>

    )

}


export default RiskAnalysis
