
import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
    Legend,
} from 'recharts'


// STEP 1: Format chart values

function formatChartValue(value, unit) {

    if (value === null || value === undefined) {
        return '—'
    }

    const numericValue = Number(value)

    if (!Number.isFinite(numericValue)) {
        return '—'
    }

    const formattedValue = numericValue.toLocaleString('en-US', {
        maximumFractionDigits: 2,
    })

    if (unit === 'Percentage') {
        return `${formattedValue}%`
    }

    if (unit === 'Persons') {
        return numericValue.toLocaleString('en-US', {
            maximumFractionDigits: 0,
        })
    }

    if (unit === 'US Dollars') {
        return `$${formattedValue}`
    }

    if (unit === 'GHS/USD') {
        return `${formattedValue} GHS/USD`
    }

    return formattedValue

}


// STEP 2: Create a custom chart tooltip

function ChartTooltip({
    active,
    payload,
    label,
    unit,
}) {

    if (!active || !payload || payload.length === 0) {
        return null
    }

    return (

        <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-lg">

            <p className="mb-2 text-sm font-semibold text-slate-800">
                Year: {label}
            </p>

            {payload.map((item) => (

                <div
                    key={item.dataKey}
                    className="mb-1 text-sm text-slate-600"
                >

                    <span className="font-medium">
                        {item.name}:
                    </span>

                    {' '}

                    {formatChartValue(item.value, unit)}

                </div>

            ))}

        </div>

    )

}


// STEP 3: Create the reusable economic chart

function EconomicChart({
    title,
    data,
    dataKey,
    color,
    unit,
    estimateDataKey,
    estimateColor = '#d97706',
}) {

    return (

        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

            {/* Chart heading */}

            <h3 className="text-lg font-semibold text-slate-800">
                {title}
            </h3>


            {/* Chart measurement */}

            {unit && (

                <p className="mt-1 text-xs text-slate-500">
                    Measurement: {unit}
                </p>

            )}


            {/* Chart area */}

            <div className="mt-6 h-80">

                <ResponsiveContainer width="100%" height="100%">

                    <LineChart
                        data={data}
                        margin={{
                            top: 10,
                            right: 20,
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


                        <YAxis
                            tick={{ fontSize: 11 }}
                            tickFormatter={(value) => {

                                return Number(value).toLocaleString('en-US', {
                                    notation: 'compact',
                                    maximumFractionDigits: 1,
                                })

                            }}
                        />


                        <Tooltip
                            content={
                                <ChartTooltip unit={unit} />
                            }
                        />


                        <Legend />


                        {/* Historical or non-estimate observations */}

                        <Line
                            type="monotone"
                            dataKey={dataKey}
                            name="Historical observations"
                            stroke={color}
                            strokeWidth={2}
                            dot={false}
                            connectNulls={false}
                        />


                        {/* Optional IMF estimate series */}

                        {estimateDataKey && (

                            <Line
                                type="monotone"
                                dataKey={estimateDataKey}
                                name="IMF estimates"
                                stroke={estimateColor}
                                strokeWidth={2}
                                strokeDasharray="6 4"
                                dot={false}
                                connectNulls={false}
                            />

                        )}

                    </LineChart>

                </ResponsiveContainer>

            </div>

        </div>

    )

}


export default EconomicChart
