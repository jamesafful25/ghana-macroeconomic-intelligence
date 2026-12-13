
import { useEffect, useState } from 'react'
import { RefreshCw, Search } from 'lucide-react'


// STEP 1: Retrieve the latest economic indicators

async function fetchLatestIndicators() {

    const response = await fetch(
        '/api/v1/indicators/latest-observations'
    )

    if (!response.ok) {
        throw new Error(
            'Unable to retrieve economic indicators.'
        )
    }

    const observations = await response.json()

    return observations
}


// STEP 2: Format observation values

function formatValue(value) {

    if (value === null || value === undefined) {
        return '—'
    }

    const numericValue = Number(value)

    if (!Number.isFinite(numericValue)) {
        return '—'
    }

    return numericValue.toLocaleString('en-US', {
        maximumFractionDigits: 4,
    })
}


// STEP 3: Format observation periods

function formatPeriod(periodEnd, frequency) {

    if (!periodEnd) {
        return '—'
    }

    if (frequency === 'Annual') {
        return periodEnd.substring(0, 4)
    }

    const date = new Date(
        `${periodEnd}T00:00:00`
    )

    return date.toLocaleDateString('en-GB', {
        day: '2-digit',
        month: 'short',
        year: 'numeric',
    })
}


// STEP 4: Main Economic Indicators component

function EconomicIndicators() {

    const [latestIndicators, setLatestIndicators] = useState([])

    const [indicatorsLoading, setIndicatorsLoading] = useState(true)

    const [indicatorsError, setIndicatorsError] = useState('')

    const [searchTerm, setSearchTerm] = useState('')


    // STEP 5: Load the latest indicators from FastAPI

    useEffect(() => {

        async function loadLatestIndicators() {

            try {

                setIndicatorsLoading(true)
                setIndicatorsError('')

                const observations = await fetchLatestIndicators()

                setLatestIndicators(observations)

            } catch (error) {

                setIndicatorsError(error.message)

            } finally {

                setIndicatorsLoading(false)

            }

        }

        loadLatestIndicators()

    }, [])


    // STEP 6: Filter indicators using the search input

    const filteredIndicators = latestIndicators.filter((item) => {

        const searchValue = searchTerm.toLowerCase().trim()

        const indicatorName = (
            item.indicator_name || ''
        ).toLowerCase()

        const indicatorCode = (
            item.indicator_code || ''
        ).toLowerCase()

        const sourceName = (
            item.source_name || ''
        ).toLowerCase()

        return (
            indicatorName.includes(searchValue) ||
            indicatorCode.includes(searchValue) ||
            sourceName.includes(searchValue)
        )

    })


    // STEP 7: Display the Economic Indicators page

    return (

        <>

            {/* Page heading */}

            <div className="flex flex-col gap-2 md:flex-row md:items-center md:justify-between">

                <div>

                    <h1 className="text-2xl font-bold text-slate-800">
                        Economic Indicators
                    </h1>

                    <p className="mt-2 text-sm text-slate-500">
                        Explore the latest available economic observations
                        across indicators and data sources.
                    </p>

                </div>

                <div className="text-sm text-slate-500">

                    {!indicatorsLoading && !indicatorsError && (

                        <span>
                            Showing {filteredIndicators.length} of {latestIndicators.length} records
                        </span>

                    )}

                </div>

            </div>


            {/* Search input */}

            {!indicatorsLoading && !indicatorsError && (

                <div className="mt-6">

                    <div className="relative max-w-xl">

                        <Search className="absolute left-3 top-1/2 h-5 w-5 -translate-y-1/2 text-slate-400" />

                        <input
                            type="text"
                            value={searchTerm}
                            onChange={(event) => setSearchTerm(event.target.value)}
                            placeholder="Search indicator name, code or data source..."
                            className="w-full rounded-lg border border-slate-200 bg-white py-3 pl-10 pr-4 text-sm text-slate-700 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
                        />

                    </div>

                </div>

            )}


            {/* Loading state */}

            {indicatorsLoading && (

                <div className="mt-8 rounded-xl border border-slate-200 bg-white p-8 text-center">

                    <RefreshCw className="mx-auto h-6 w-6 animate-spin text-blue-600" />

                    <p className="mt-3 text-sm text-slate-500">
                        Retrieving economic indicators...
                    </p>

                </div>

            )}


            {/* Error state */}

            {indicatorsError && (

                <div className="mt-8 rounded-xl border border-red-200 bg-red-50 p-6">

                    <p className="text-sm text-red-700">
                        {indicatorsError}
                    </p>

                </div>

            )}


            {/* Empty database state */}

            {!indicatorsLoading &&
                !indicatorsError &&
                latestIndicators.length === 0 && (

                    <div className="mt-8 rounded-xl border border-slate-200 bg-white p-8 text-center">

                        <p className="text-sm text-slate-500">
                            No economic indicators were found.
                        </p>

                    </div>

                )}


            {/* Economic Indicators table */}

            {!indicatorsLoading &&
                !indicatorsError &&
                latestIndicators.length > 0 && (

                    <div className="mt-8 rounded-xl border border-slate-200 bg-white shadow-sm">

                        <div className="max-h-[650px] overflow-auto">

                            <table className="w-full min-w-[1050px] table-fixed border-collapse">

                                <colgroup>

                                    <col className="w-[27%]" />
                                    <col className="w-[18%]" />
                                    <col className="w-[11%]" />
                                    <col className="w-[14%]" />
                                    <col className="w-[18%]" />
                                    <col className="w-[12%]" />

                                </colgroup>


                                {/* Table header */}

                                <thead className="sticky top-0 z-10 bg-slate-50">

                                    <tr>

                                        <th className="px-4 py-4 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
                                            Indicator
                                        </th>

                                        <th className="px-4 py-4 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
                                            Source
                                        </th>

                                        <th className="px-4 py-4 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
                                            Frequency
                                        </th>

                                        <th className="px-4 py-4 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
                                            Latest Period
                                        </th>

                                        <th className="px-4 py-4 text-right text-xs font-semibold uppercase tracking-wider text-slate-500">
                                            Latest Value
                                        </th>

                                        <th className="px-4 py-4 text-left text-xs font-semibold uppercase tracking-wider text-slate-500">
                                            Status
                                        </th>

                                    </tr>

                                </thead>


                                {/* Table body */}

                                <tbody className="divide-y divide-slate-100">

                                    {filteredIndicators.map((item) => {

                                        const hasObservation =
                                            item.observation_id !== null &&
                                            item.observation_id !== undefined

                                        const statusStyle =
                                            item.observation_status === 'Actual'
                                                ? 'bg-green-100 text-green-700'
                                                : item.observation_status === 'Estimate'
                                                    ? 'bg-amber-100 text-amber-700'
                                                    : 'bg-slate-100 text-slate-600'

                                        return (

                                            <tr
                                                key={`${item.indicator_id}-${item.source_code || 'no-source'}`}
                                                className="transition-colors hover:bg-slate-50"
                                            >

                                                <td className="break-words px-4 py-3 align-top">

                                                    <p className="text-sm font-medium text-slate-800">
                                                        {item.indicator_name}
                                                    </p>

                                                    <p className="mt-1 break-all text-xs text-slate-400">
                                                        {item.indicator_code}
                                                    </p>

                                                </td>


                                                <td className="break-words px-4 py-3 text-sm text-slate-600 align-top">
                                                    {item.source_name || '—'}
                                                </td>


                                                <td className="break-words px-4 py-3 text-sm text-slate-600 align-top">
                                                    {item.frequency}
                                                </td>


                                                <td className="whitespace-nowrap px-4 py-3 text-sm text-slate-600 align-top">
                                                    {formatPeriod(
                                                        item.period_end,
                                                        item.frequency
                                                    )}
                                                </td>


                                                <td className="px-4 py-3 text-right align-top">

                                                    <p className="break-words text-sm font-semibold text-slate-800">
                                                        {hasObservation
                                                            ? formatValue(item.value)
                                                            : '—'}
                                                    </p>

                                                    <p className="mt-1 break-words text-xs text-slate-400">
                                                        {item.unit}
                                                    </p>

                                                </td>


                                                <td className="px-4 py-3 align-top">

                                                    {hasObservation ? (

                                                        <span className={`inline-flex whitespace-nowrap rounded-full px-2.5 py-1 text-xs font-medium ${statusStyle}`}>
                                                            {item.observation_status}
                                                        </span>

                                                    ) : (

                                                        <span className="text-xs text-slate-400">
                                                            No observations
                                                        </span>

                                                    )}

                                                </td>

                                            </tr>

                                        )

                                    })}

                                </tbody>

                            </table>

                        </div>


                        {/* No search results */}

                        {filteredIndicators.length === 0 && (

                            <div className="px-6 py-12 text-center">

                                <p className="text-sm font-medium text-slate-700">
                                    No matching indicators found.
                                </p>

                                <p className="mt-2 text-xs text-slate-500">
                                    Try another indicator name, code or data source.
                                </p>

                            </div>

                        )}


                        {/* Table footer */}

                        <div className="border-t border-slate-100 px-5 py-4">

                            <p className="text-xs text-slate-500">
                                Each row represents the latest observation
                                for an indicator and its data source.
                                Observation status is preserved from the database.
                            </p>

                        </div>

                    </div>

                )}

        </>

    )

}

export default EconomicIndicators
