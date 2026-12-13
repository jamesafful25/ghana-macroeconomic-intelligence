
import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    Legend,
    ResponsiveContainer,
} from 'recharts'


// STEP 1: Create the comparison chart

function GrowthInflationComparison({
    gdpHistory,
    inflationHistory,
}) {


    // STEP 2: Match GDP and inflation observations by year

    const inflationByYear = {}


    inflationHistory.forEach((observation) => {

        inflationByYear[observation.year] =
            observation.inflation

    })


    // STEP 3: Build the combined comparison dataset

    const comparisonData = gdpHistory.map((observation) => {

        const inflationValue =
            inflationByYear[observation.year]


        return {

            year: observation.year,

            gdpGrowth: observation.gdpGrowth,

            inflation: inflationValue,

        }

    }).filter((observation) => {

        return observation.inflation !== undefined

    })


    // STEP 4: Display the comparison chart

    return (

        <section>

            <div className="mb-4">

                <h2 className="text-lg font-semibold text-slate-800">
                    GDP Growth and Inflation Comparison
                </h2>

                <p className="mt-1 text-sm text-slate-500">
                    Historical relationship between economic growth
                    and consumer price inflation in Ghana.
                </p>

            </div>


            <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">


                {/* Chart heading */}

                <h3 className="text-base font-semibold text-slate-800">
                    GDP Growth versus Inflation
                </h3>


                <p className="mt-1 text-xs text-slate-500">
                    Both indicators are measured in percentages.
                    Each has its own vertical axis.
                </p>


                {/* Chart area */}

                <div className="mt-6 h-96">

                    <ResponsiveContainer width="100%" height="100%">

                        <LineChart
                            data={comparisonData}
                            margin={{
                                top: 10,
                                right: 25,
                                left: 10,
                                bottom: 5,
                            }}
                        >

                            <CartesianGrid
                                strokeDasharray="3 3"
                                stroke="#e2e8f0"
                            />


                            <XAxis
                                dataKey="year"
                                tick={{ fontSize: 11 }}
                                minTickGap={25}
                            />


                            {/* Left axis: GDP growth */}

                            <YAxis
                                yAxisId="gdp"
                                orientation="left"
                                tick={{ fontSize: 11 }}
                                tickFormatter={(value) => `${value}%`}
                            />


                            {/* Right axis: Inflation */}

                            <YAxis
                                yAxisId="inflation"
                                orientation="right"
                                tick={{ fontSize: 11 }}
                                tickFormatter={(value) => `${value}%`}
                            />


                            <Tooltip
                                formatter={(value, name) => {

                                    return [
                                        `${Number(value).toFixed(2)}%`,
                                        name,
                                    ]

                                }}
                                labelFormatter={(year) => `Year: ${year}`}
                            />


                            <Legend />


                            {/* GDP growth line */}

                            <Line
                                yAxisId="gdp"
                                type="monotone"
                                dataKey="gdpGrowth"
                                name="GDP Growth"
                                stroke="#2563eb"
                                strokeWidth={2}
                                dot={false}
                                connectNulls={false}
                            />


                            {/* Inflation line */}

                            <Line
                                yAxisId="inflation"
                                type="monotone"
                                dataKey="inflation"
                                name="Inflation"
                                stroke="#d97706"
                                strokeWidth={2}
                                dot={false}
                                connectNulls={false}
                            />


                        </LineChart>

                    </ResponsiveContainer>

                </div>


                {/* Interpretation note */}

                <div className="mt-5 rounded-lg bg-blue-50 p-4">

                    <p className="text-sm leading-6 text-blue-900">

                        Comparing GDP growth and inflation helps identify
                        periods when economic expansion and price
                        pressures move together or diverge. Their
                        relationship alone does not establish
                        causation.

                    </p>

                </div>


            </div>

        </section>

    )

}


export default GrowthInflationComparison
