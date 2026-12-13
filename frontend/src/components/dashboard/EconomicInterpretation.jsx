
import {
    TrendingUp,
    Activity,
    DollarSign,
    Users,
    Wallet,
    Landmark,
    BriefcaseBusiness,
} from 'lucide-react'


// STEP 1: Define interpretation rules

function interpretIndicator(key, value, status) {

    if (value === null || value === undefined) {

        return 'No observation is available for interpretation.'

    }


    const numericValue = Number(value)


    if (!Number.isFinite(numericValue)) {

        return 'The available value cannot be interpreted.'

    }


    // GDP growth interpretation

    if (key === 'gdp') {

        if (numericValue < 0) {

            return 'Negative GDP growth indicates an economic contraction.'

        }

        if (numericValue < 3) {

            return 'GDP is growing slowly, suggesting relatively weak economic expansion.'

        }

        if (numericValue < 6) {

            return 'GDP is expanding at a moderate pace.'

        }

        return 'GDP is recording relatively strong economic expansion.'

    }


    // Inflation interpretation

    if (key === 'inflation') {

        if (numericValue >= 20) {

            return 'High inflation indicates significant pressure on purchasing power and the cost of living.'

        }

        if (numericValue >= 10) {

            return 'Inflation remains elevated and may continue to put pressure on household purchasing power.'

        }

        if (numericValue >= 5) {

            return 'Inflation is moderate, although price increases continue to affect purchasing power.'

        }

        return 'Inflation is relatively low, indicating slower growth in the general price level.'

    }


    // Exchange rate interpretation

    if (key === 'exchangeRate') {

        return 'This is the annual average official exchange rate. A higher GHS-per-US-dollar value indicates a weaker cedi against the US dollar. A single observation does not establish the direction of recent currency movement.'

    }


    // Population interpretation

    if (key === 'population') {

        return 'Population size provides context for labour supply, domestic demand, public service requirements and long-term economic planning.'

    }


    // GDP per capita interpretation

    if (key === 'gdpPerCapita') {

        return 'GDP per capita measures average economic output per person. It is not the same as average household income or individual living standards.'

    }


    // Unemployment interpretation

    if (key === 'unemployment') {

        return 'The reported unemployment rate measures the share of the labour force that is unemployed. It should be considered alongside labour-force participation, underemployment and informal employment.'

    }


    // Government debt interpretation

    if (key === 'governmentDebt') {

        if (status === 'Estimate') {

            return 'This is an IMF estimate, not a current actual observation. It represents projected gross government debt relative to GDP and should be interpreted as a forecast.'

        }

        return 'Gross government debt relative to GDP provides an indication of the size of public debt compared with the economy. It should be assessed alongside interest costs, revenue, maturity structure and economic growth.'

    }


    return 'No interpretation rule is currently available for this indicator.'

}


// STEP 2: Define indicator presentation

const interpretationDetails = {

    gdp: {
        icon: TrendingUp,
        title: 'GDP Growth',
        color: 'text-blue-600',
        background: 'bg-blue-50',
    },

    inflation: {
        icon: Activity,
        title: 'Inflation',
        color: 'text-amber-600',
        background: 'bg-amber-50',
    },

    exchangeRate: {
        icon: DollarSign,
        title: 'Exchange Rate',
        color: 'text-emerald-600',
        background: 'bg-emerald-50',
    },

    population: {
        icon: Users,
        title: 'Population',
        color: 'text-violet-600',
        background: 'bg-violet-50',
    },

    gdpPerCapita: {
        icon: Wallet,
        title: 'GDP per Capita',
        color: 'text-cyan-600',
        background: 'bg-cyan-50',
    },

    unemployment: {
        icon: BriefcaseBusiness,
        title: 'Unemployment',
        color: 'text-pink-600',
        background: 'bg-pink-50',
    },

    governmentDebt: {
        icon: Landmark,
        title: 'Government Gross Debt',
        color: 'text-slate-600',
        background: 'bg-slate-100',
    },

}


// STEP 3: Create the interpretation component

function EconomicInterpretation({ economicData }) {

    return (

        <section>

            <div className="mb-4">

                <h2 className="text-lg font-semibold text-slate-800">
                    Economic Interpretation
                </h2>

                <p className="mt-1 text-sm text-slate-500">
                    Analytical interpretation of the latest available economic indicators.
                </p>

            </div>


            <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">


                {Object.keys(interpretationDetails).map((key) => {

                    const details = interpretationDetails[key]

                    const Icon = details.icon

                    const indicatorData = economicData[key]

                    const observation = indicatorData.latest

                    const interpretation = interpretIndicator(
                        key,
                        observation.value,
                        observation.observation_status
                    )


                    return (

                        <div
                            key={key}
                            className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
                        >

                            <div className="flex items-center gap-3">

                                <div className={`rounded-lg p-3 ${details.background}`}>

                                    <Icon
                                        size={22}
                                        className={details.color}
                                    />

                                </div>


                                <div>

                                    <h3 className="font-semibold text-slate-800">
                                        {details.title}
                                    </h3>

                                    <p className="text-xs text-slate-500">
                                        {observation.period_end.substring(0, 4)}
                                        {' | '}
                                        {observation.observation_status}
                                    </p>

                                </div>

                            </div>


                            <p className="mt-4 text-sm leading-6 text-slate-600">
                                {interpretation}
                            </p>

                        </div>

                    )

                })}


            </div>


            <p className="mt-4 text-xs leading-5 text-slate-500">

                These interpretations are rule-based analytical descriptions,
                not official economic forecasts or policy recommendations.
                Indicator definitions, data status and source limitations
                should be considered when interpreting the results.

            </p>

        </section>

    )

}


export default EconomicInterpretation
