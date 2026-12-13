
function MetricCard({
    title,
    value,
    unit,
    description,
    icon: Icon,
}) {

    // STEP 1: Define a colour theme for each indicator

    const cardThemes = {

        'GDP Growth': {
            background: 'bg-blue-50',
            border: 'border-blue-200',
            iconBackground: 'bg-blue-100',
            iconColor: 'text-blue-700',
            valueColor: 'text-blue-900',
        },

        'Inflation': {
            background: 'bg-rose-50',
            border: 'border-rose-200',
            iconBackground: 'bg-rose-100',
            iconColor: 'text-rose-700',
            valueColor: 'text-rose-900',
        },

        'Official Exchange Rate': {
            background: 'bg-teal-50',
            border: 'border-teal-200',
            iconBackground: 'bg-teal-100',
            iconColor: 'text-teal-700',
            valueColor: 'text-teal-900',
        },

        'Population': {
            background: 'bg-purple-50',
            border: 'border-purple-200',
            iconBackground: 'bg-purple-100',
            iconColor: 'text-purple-700',
            valueColor: 'text-purple-900',
        },

        'GDP per Capita': {
            background: 'bg-amber-50',
            border: 'border-amber-200',
            iconBackground: 'bg-amber-100',
            iconColor: 'text-amber-700',
            valueColor: 'text-amber-900',
        },

        'Unemployment': {
            background: 'bg-emerald-50',
            border: 'border-emerald-200',
            iconBackground: 'bg-emerald-100',
            iconColor: 'text-emerald-700',
            valueColor: 'text-emerald-900',
        },

        'Government Gross Debt': {
            background: 'bg-indigo-50',
            border: 'border-indigo-200',
            iconBackground: 'bg-indigo-100',
            iconColor: 'text-indigo-700',
            valueColor: 'text-indigo-950',
        },

    }


    // STEP 2: Select the appropriate theme

    const theme = cardThemes[title] || cardThemes['GDP Growth']


    // STEP 3: Identify whether the observation is an estimate

    const isEstimate = description.includes('Estimate')


    // STEP 4: Display the metric card

    return (

        <div
            className={`
                relative
                overflow-hidden
                rounded-xl
                border
                ${theme.border}
                ${theme.background}
                p-6
                shadow-sm
                transition-all
                duration-200
                hover:-translate-y-1
                hover:shadow-md
            `}
        >

            {/* Decorative top accent */}

            <div
                className={`
                    absolute
                    left-0
                    top-0
                    h-1
                    w-full
                    ${isEstimate ? 'bg-amber-400' : 'bg-transparent'}
                `}
            />


            {/* Card heading */}

            <div className="flex items-center justify-between">

                <h3 className="text-sm font-semibold text-slate-700">
                    {title}
                </h3>

                <div
                    className={`
                        rounded-lg
                        ${theme.iconBackground}
                        ${theme.iconColor}
                        p-2.5
                    `}
                >
                    <Icon size={21} />
                </div>

            </div>


            {/* Indicator value */}

            <div className="mt-5">

                <div className="flex items-baseline gap-1">

                    <p className={`text-3xl font-bold ${theme.valueColor}`}>
                        {value}
                    </p>

                    <span className="text-sm font-medium text-slate-600">
                        {unit}
                    </span>

                </div>


                {/* Observation source and status */}

                <p
                    className={`
                        mt-3
                        text-xs
                        ${isEstimate
                            ? 'font-semibold text-amber-700'
                            : 'text-slate-600'
                        }
                    `}
                >
                    {description}
                </p>

            </div>

        </div>

    )

}


export default MetricCard
