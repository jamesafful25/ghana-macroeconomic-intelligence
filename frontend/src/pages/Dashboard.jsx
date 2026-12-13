
import { useEffect, useState } from 'react'

import {
    TrendingUp,
    Activity,
    DollarSign,
    AlertTriangle,
    ShieldAlert,
    Users,
    Wallet,
    Landmark,
    BriefcaseBusiness,
} from 'lucide-react'

import MetricCard from '../components/dashboard/MetricCard'
import EconomicChart from '../components/dashboard/EconomicChart'
import EconomicInterpretation from '../components/dashboard/EconomicInterpretation'
import GrowthInflationComparison from '../components/dashboard/GrowthInflationComparison'


// STEP 1: Define the seven economic indicators

const indicators = [

    {
        key: 'gdp',
        title: 'GDP Growth',
        code: 'NY.GDP.MKTP.KD.ZG',
        sourceName: 'World Bank',
        icon: TrendingUp,
        chartTitle: 'Historical GDP Growth',
        chartColor: '#2563eb',
        dataKey: 'gdpGrowth',
        unit: 'Percentage',
        cardUnit: '%',
    },

    {
        key: 'inflation',
        title: 'Inflation',
        code: 'FP.CPI.TOTL.ZG',
        sourceName: 'World Bank',
        icon: Activity,
        chartTitle: 'Historical Inflation',
        chartColor: '#d97706',
        dataKey: 'inflation',
        unit: 'Percentage',
        cardUnit: '%',
    },

    {
        key: 'exchangeRate',
        title: 'Official Exchange Rate',
        code: 'PA.NUS.FCRF',
        sourceName: 'World Bank',
        icon: DollarSign,
        chartTitle: 'Historical Exchange Rate',
        chartColor: '#059669',
        dataKey: 'exchangeRate',
        unit: 'GHS/USD',
        cardUnit: 'GHS/USD',
    },

    {
        key: 'population',
        title: 'Population',
        code: 'SP.POP.TOTL',
        sourceName: 'World Bank',
        icon: Users,
        chartTitle: 'Ghana Population',
        chartColor: '#7c3aed',
        dataKey: 'population',
        unit: 'Persons',
        cardUnit: 'people',
    },

    {
        key: 'gdpPerCapita',
        title: 'GDP per Capita',
        code: 'NY.GDP.PCAP.CD',
        sourceName: 'World Bank',
        icon: Wallet,
        chartTitle: 'GDP per Capita',
        chartColor: '#0891b2',
        dataKey: 'gdpPerCapita',
        unit: 'US Dollars',
        cardUnit: 'USD',
    },

    {
        key: 'unemployment',
        title: 'Unemployment',
        code: 'SL.UEM.TOTL.ZS',
        sourceName: 'World Bank',
        icon: BriefcaseBusiness,
        chartTitle: 'Unemployment Rate',
        chartColor: '#db2777',
        dataKey: 'unemployment',
        unit: 'Percentage',
        cardUnit: '%',
    },

    {
        key: 'governmentDebt',
        title: 'Government Gross Debt',
        code: 'GGXWDG_NGDP',
        sourceName: 'International Monetary Fund',
        icon: Landmark,
        chartTitle: 'Government Gross Debt (% of GDP)',
        chartColor: '#475569',
        dataKey: 'historicalDebt',
        estimateDataKey: 'estimatedDebt',
        unit: 'Percentage',
        cardUnit: '% of GDP',
    },

]


// STEP 2: Retrieve observations for one indicator

async function fetchIndicator(indicator) {

    const parameters = new URLSearchParams({

        indicator_code: indicator.code,

        source_name: indicator.sourceName,

        limit: '500',

        offset: '0',

    })


    const response = await fetch(
        `/api/v1/observations/dashboard?${parameters.toString()}`
    )


    if (!response.ok) {

        throw new Error(
            `Unable to retrieve ${indicator.title}`
        )

    }


    const observations = await response.json()


    if (observations.length === 0) {

        throw new Error(
            `No observations found for ${indicator.title}`
        )

    }


    // STEP 3: Sort observations from earliest to latest

    observations.sort((first, second) => {

        return (
            new Date(first.period_end) -
            new Date(second.period_end)
        )

    })


    // STEP 4: Identify the latest observation

    const latestObservation =
        observations[observations.length - 1]


    // STEP 5: Transform observations into chart data

    const chartData = observations.map((observation) => {

        const year = new Date(
            `${observation.period_end}T00:00:00`
        ).getFullYear()


        // Separate IMF estimates from other observations

        if (indicator.key === 'governmentDebt') {

            const isEstimate =
                observation.observation_status === 'Estimate'

            return {

                year: year,

                historicalDebt: isEstimate
                    ? null
                    : Number(observation.value),

                estimatedDebt: isEstimate
                    ? Number(observation.value)
                    : null,

            }

        }


        // Transform ordinary indicator observations

        return {

            year: year,

            [indicator.dataKey]: Number(observation.value),

        }

    })


    // STEP 6: Return latest and historical data

    return {

        latest: latestObservation,

        history: chartData,

    }

}


// STEP 7: Format indicator values

function formatValue(value, indicator) {

    if (value === null || value === undefined) {
        return '—'
    }


    const numericValue = Number(value)


    if (!Number.isFinite(numericValue)) {
        return '—'
    }


    if (indicator.key === 'population') {

        return numericValue.toLocaleString('en-US', {
            maximumFractionDigits: 0,
        })

    }


    if (indicator.key === 'gdpPerCapita') {

        return numericValue.toLocaleString('en-US', {
            maximumFractionDigits: 2,
        })

    }


    return numericValue.toLocaleString('en-US', {
        maximumFractionDigits: 4,
    })

}


// STEP 8: Create the dashboard component

function Dashboard() {

    const [economicData, setEconomicData] = useState({})

    const [loading, setLoading] = useState(true)

    const [error, setError] = useState('')


    // STEP 9: Retrieve all seven indicators

    useEffect(() => {

        async function loadDashboardData() {

            try {

                setLoading(true)

                setError('')


                const results = await Promise.all(

                    indicators.map(async (indicator) => {

                        const result = await fetchIndicator(
                            indicator
                        )


                        return {

                            key: indicator.key,

                            latest: result.latest,

                            history: result.history,

                        }

                    })

                )


                // Organise results by indicator key

                const dashboardData = {}


                results.forEach((result) => {

                    dashboardData[result.key] = {

                        latest: result.latest,

                        history: result.history,

                    }

                })


                setEconomicData(dashboardData)


            } catch (error) {

                setError(error.message)

            } finally {

                setLoading(false)

            }

        }


        loadDashboardData()

    }, [])


    // STEP 10: Display the dashboard

    return (

        <div className="space-y-8">


            {/* Dashboard heading */}

            <div>

                <h1 className="text-2xl font-bold text-slate-800">
                    Economic Intelligence Dashboard
                </h1>

                <p className="mt-2 text-sm text-slate-500">
                    Overview of Ghana's macroeconomic performance,
                    economic indicators and economic risks.
                </p>

            </div>


            {/* Loading state */}

            {loading && (

                <p className="text-sm text-blue-600">
                    Retrieving seven economic indicators...
                </p>

            )}


            {/* Error state */}

            {error && (

                <p className="rounded-lg bg-red-50 p-4 text-sm text-red-600">
                    Unable to load dashboard data: {error}
                </p>

            )}


            {!loading && !error && (

                <>


                    {/* STEP 11: Display seven metric cards */}

                    <section>

                        <h2 className="mb-4 text-lg font-semibold text-slate-800">
                            Latest Economic Indicators
                        </h2>


                        <div className="grid grid-cols-1 gap-6 md:grid-cols-2 xl:grid-cols-3">


                            {indicators.map((indicator) => {

                                const indicatorData =
                                    economicData[indicator.key]


                                const observation =
                                    indicatorData.latest


                                const value = formatValue(
                                    observation.value,
                                    indicator
                                )


                                const year = new Date(
                                    `${observation.period_end}T00:00:00`
                                ).getFullYear()


                                const description =

                                    `${observation.source_name} | ` +
                                    `${year} | ` +
                                    `${observation.observation_status}`


                                return (

                                    <MetricCard

                                        key={indicator.key}

                                        title={indicator.title}

                                        value={value}

                                        unit={indicator.cardUnit}

                                        description={description}

                                        icon={indicator.icon}

                                    />

                                )

                            })}


                        </div>

                    </section>



                    {/* STEP 12: Display seven historical charts */}

                    <section>

                        <h2 className="mb-4 text-lg font-semibold text-slate-800">
                            Historical Economic Trends
                        </h2>


                        <div className="grid grid-cols-1 gap-6 xl:grid-cols-2">


                            {indicators.map((indicator) => (

                                <EconomicChart

                                    key={indicator.key}

                                    title={indicator.chartTitle}

                                    data={economicData[indicator.key].history}

                                    dataKey={indicator.dataKey}

                                    color={indicator.chartColor}

                                    unit={indicator.unit}

                                    estimateDataKey={indicator.estimateDataKey}

                                />

                            ))}


                        </div>

                    </section>



                    {/* STEP 13: GDP Growth and Inflation Comparison */}

                    <GrowthInflationComparison

                        gdpHistory={economicData.gdp.history}

                        inflationHistory={economicData.inflation.history}

                    />



                    {/* STEP 14: Economic interpretation */}

                    <EconomicInterpretation
                        economicData={economicData}
                    />



                    {/* STEP 15: Economic risk summary */}

                    <section>

                        <h2 className="mb-4 text-lg font-semibold text-slate-800">
                            Economic Risk Overview
                        </h2>


                        <div className="grid grid-cols-1 gap-4 md:grid-cols-3">


                            <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">

                                <p className="text-sm text-slate-500">
                                    High Risk
                                </p>

                                <h3 className="mt-2 text-3xl font-bold text-red-600">
                                    61
                                </h3>

                                <p className="mt-1 text-xs text-slate-500">
                                    31.9% of assessed observations
                                </p>

                            </div>


                            <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">

                                <p className="text-sm text-slate-500">
                                    Moderate Risk
                                </p>

                                <h3 className="mt-2 text-3xl font-bold text-amber-600">
                                    40
                                </h3>

                                <p className="mt-1 text-xs text-slate-500">
                                    20.9% of assessed observations
                                </p>

                            </div>


                            <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">

                                <p className="text-sm text-slate-500">
                                    Low Risk
                                </p>

                                <h3 className="mt-2 text-3xl font-bold text-emerald-600">
                                    90
                                </h3>

                                <p className="mt-1 text-xs text-slate-500">
                                    47.1% of assessed observations
                                </p>

                            </div>


                        </div>

                    </section>



                    {/* STEP 16: Anomaly detection summary */}

                    <section>

                        <h2 className="mb-4 text-lg font-semibold text-slate-800">
                            Anomaly Detection Summary
                        </h2>


                        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">


                            <div className="flex items-center gap-4">

                                <div className="rounded-lg bg-amber-50 p-3">

                                    <AlertTriangle
                                        size={28}
                                        className="text-amber-600"
                                    />

                                </div>


                                <div>

                                    <p className="text-sm text-slate-500">
                                        Total Flagged Observations
                                    </p>

                                    <h3 className="text-3xl font-bold text-slate-800">
                                        16
                                    </h3>

                                </div>

                            </div>



                            <div className="mt-6 grid grid-cols-1 gap-4 md:grid-cols-3">


                                <div>

                                    <p className="text-sm text-slate-500">
                                        GDP Growth
                                    </p>

                                    <p className="mt-1 text-xl font-semibold text-slate-800">
                                        9 anomalies
                                    </p>

                                </div>


                                <div>

                                    <p className="text-sm text-slate-500">
                                        Inflation
                                    </p>

                                    <p className="mt-1 text-xl font-semibold text-slate-800">
                                        4 anomalies
                                    </p>

                                </div>


                                <div>

                                    <p className="text-sm text-slate-500">
                                        Exchange Rate
                                    </p>

                                    <p className="mt-1 text-xl font-semibold text-slate-800">
                                        3 anomalies
                                    </p>

                                </div>


                            </div>

                        </div>

                    </section>



                    {/* STEP 17: Data interpretation notice */}

                    <section className="rounded-xl border border-blue-200 bg-blue-50 p-5">

                        <div className="flex items-center gap-2">

                            <ShieldAlert
                                size={20}
                                className="text-blue-700"
                            />

                            <h2 className="font-semibold text-blue-900">
                                Data and Assessment Notes
                            </h2>

                        </div>


                        <p className="mt-3 text-sm leading-6 text-blue-900">

                            Historical observations are retrieved from
                            the World Bank and International Monetary
                            Fund through the FastAPI backend.

                        </p>


                        <p className="mt-2 text-sm leading-6 text-blue-900">

                            Government gross debt includes IMF
                            estimates. Estimated observations are
                            displayed separately from non-estimate
                            observations in its chart.

                        </p>


                        <p className="mt-2 text-sm leading-6 text-blue-900">

                            Economic interpretations use transparent,
                            rule-based descriptions. They are not
                            official economic forecasts or policy
                            recommendations.

                        </p>


                        <p className="mt-2 text-sm leading-6 text-blue-900">

                            Risk and anomaly summaries display results
                            from previously completed Python
                            assessments. They are not yet refreshed
                            automatically by the dashboard.

                        </p>


                        <p className="mt-2 text-sm leading-6 text-blue-900">

                            The World Bank observations currently carry
                            Unclassified status. They should not be
                            interpreted as independently verified
                            actual data.

                        </p>


                    </section>



                    {/* Data sources */}

                    <p className="text-xs text-slate-500">

                        Indicator sources: World Bank and International
                        Monetary Fund. Risk and anomaly summaries:
                        completed project assessments.

                    </p>


                </>

            )}


        </div>

    )

}


export default Dashboard
