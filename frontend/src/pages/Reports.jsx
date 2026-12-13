
import {
    FileText,
    FileDown,
    BookOpen,
    CalendarDays,
    ShieldCheck,
    BarChart3,
    AlertTriangle,
} from 'lucide-react'


// STEP 1: Define the available report.

function Reports() {

    const reports = [
        {
            id: 1,
            title: 'Ghana Economic Intelligence Report',

            description:
                'Consolidated assessment of GDP growth, inflation, exchange-rate movements, anomaly detection and economic risk indicators.',

            period: '2026 Reporting Period',

            generatedDate: '30 November 2026',

            format: 'PDF',

            filename: 'ghana_economic_intelligence_report.pdf',

            downloadUrl: '/api/v1/reports/download',
        },
    ]


    // STEP 2: Define report statistics and visual themes.

    const reportStatistics = [
        {
            label: 'Historical Observations',
            value: 191,
            icon: BarChart3,
            theme: {
                card: 'bg-blue-50 border-blue-200',
                icon: 'bg-blue-100 text-blue-700',
                value: 'text-blue-700',
            },
        },
        {
            label: 'Economic Indicators',
            value: 3,
            icon: BookOpen,
            theme: {
                card: 'bg-purple-50 border-purple-200',
                icon: 'bg-purple-100 text-purple-700',
                value: 'text-purple-700',
            },
        },
        {
            label: 'Anomaly Flags',
            value: 16,
            icon: AlertTriangle,
            theme: {
                card: 'bg-amber-50 border-amber-200',
                icon: 'bg-amber-100 text-amber-700',
                value: 'text-amber-700',
            },
        },
    ]


    // STEP 3: Define report coverage.

    const reportSections = [
        {
            title: 'GDP Growth Analysis',
            theme: 'bg-blue-50 border-blue-200 text-blue-700',
        },
        {
            title: 'Inflation Analysis',
            theme: 'bg-rose-50 border-rose-200 text-rose-700',
        },
        {
            title: 'Exchange Rate Analysis',
            theme: 'bg-teal-50 border-teal-200 text-teal-700',
        },
        {
            title: 'Economic Anomaly Detection',
            theme: 'bg-amber-50 border-amber-200 text-amber-700',
        },
        {
            title: 'Economic Risk Assessment',
            theme: 'bg-red-50 border-red-200 text-red-700',
        },
        {
            title: 'Forecast Model Evaluation',
            theme: 'bg-indigo-50 border-indigo-200 text-indigo-700',
        },
        {
            title: 'Methodology and Limitations',
            theme: 'bg-sky-50 border-sky-200 text-sky-700',
        },
        {
            title: 'Analytical Assessment Appendices',
            theme: 'bg-purple-50 border-purple-200 text-purple-700',
        },
    ]


    // STEP 4: Render the Reports page.

    return (

        <div className="space-y-8">

            {/* SECTION 1: PAGE HEADING */}

            <div>

                <div className="flex items-center gap-3">

                    <div className="rounded-xl bg-blue-100 p-3">

                        <FileText
                            size={26}
                            className="text-blue-700"
                        />

                    </div>

                    <h1 className="text-2xl font-bold text-slate-800">
                        Economic Intelligence Reports
                    </h1>

                </div>

                <p className="mt-2 text-sm text-slate-500">
                    Access consolidated Ghana macroeconomic analysis,
                    forecasting results and economic risk assessments.
                </p>

            </div>


            {/* SECTION 2: REPORT AVAILABILITY SUMMARY */}

            <div className="overflow-hidden rounded-xl border border-blue-200 bg-blue-50 p-6 shadow-sm transition hover:shadow-md">

                <div className="flex items-center gap-4">

                    <div className="rounded-xl bg-blue-100 p-3">

                        <BookOpen
                            size={28}
                            className="text-blue-700"
                        />

                    </div>

                    <div>

                        <p className="text-sm font-medium text-blue-800">
                            Available Reports
                        </p>

                        <h2 className="mt-1 text-3xl font-bold text-blue-700">
                            {reports.length}
                        </h2>

                        <p className="mt-1 text-xs text-blue-700">
                            Consolidated economic intelligence report
                        </p>

                    </div>

                </div>

            </div>


            {/* SECTION 3: REPORT STATISTICS */}

            <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">

                {reportStatistics.map((statistic) => {

                    const StatisticIcon = statistic.icon

                    return (

                        <div
                            key={statistic.label}
                            className={`overflow-hidden rounded-xl border p-5 shadow-sm transition hover:shadow-md ${statistic.theme.card}`}
                        >

                            <div className="flex items-center justify-between">

                                <div>

                                    <p className="text-sm font-medium text-slate-700">
                                        {statistic.label}
                                    </p>

                                    <p className={`mt-3 text-3xl font-bold ${statistic.theme.value}`}>
                                        {statistic.value}
                                    </p>

                                </div>

                                <div className={`rounded-xl p-3 ${statistic.theme.icon}`}>

                                    <StatisticIcon size={24} />

                                </div>

                            </div>

                        </div>

                    )

                })}

            </div>


            {/* SECTION 4: PUBLISHED REPORTS */}

            <div>

                <div className="mb-4 flex items-center gap-3">

                    <div className="rounded-lg bg-indigo-100 p-2">

                        <FileText
                            size={21}
                            className="text-indigo-700"
                        />

                    </div>

                    <h2 className="text-lg font-semibold text-slate-800">
                        Published Reports
                    </h2>

                </div>


                <div className="space-y-5">

                    {reports.map((report) => (

                        <div
                            key={report.id}
                            className="overflow-hidden rounded-xl border border-indigo-200 bg-indigo-50 p-6 shadow-sm transition hover:shadow-md"
                        >

                            <div className="flex flex-col justify-between gap-5 md:flex-row md:items-center">

                                {/* REPORT INFORMATION */}

                                <div className="flex gap-4">

                                    <div className="h-fit rounded-xl bg-indigo-100 p-3">

                                        <FileText
                                            size={28}
                                            className="text-indigo-700"
                                        />

                                    </div>

                                    <div>

                                        <h3 className="font-semibold text-indigo-950">
                                            {report.title}
                                        </h3>

                                        <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-600">
                                            {report.description}
                                        </p>

                                        <div className="mt-4 flex flex-wrap gap-4 text-xs text-slate-600">

                                            <span className="flex items-center gap-2">

                                                <CalendarDays
                                                    size={15}
                                                    className="text-indigo-600"
                                                />

                                                {report.period}

                                            </span>

                                            <span className="flex items-center gap-2">

                                                <FileText
                                                    size={15}
                                                    className="text-indigo-600"
                                                />

                                                {report.format}

                                            </span>

                                            <span className="flex items-center gap-2">

                                                <CalendarDays
                                                    size={15}
                                                    className="text-indigo-600"
                                                />

                                                Generated: {report.generatedDate}

                                            </span>

                                        </div>

                                    </div>

                                </div>


                                {/* REPORT STATUS */}

                                <div className="flex w-fit items-center gap-2 rounded-full border border-emerald-200 bg-emerald-50 px-4 py-2">

                                    <ShieldCheck
                                        size={18}
                                        className="text-emerald-700"
                                    />

                                    <span className="text-xs font-semibold text-emerald-800">
                                        Generated report
                                    </span>

                                </div>

                            </div>


                            {/* PDF DOWNLOAD */}

                            <div className="mt-6 flex flex-col gap-4 border-t border-indigo-200 pt-5 sm:flex-row sm:items-center sm:justify-between">

                                <p className="break-all text-xs text-slate-600">
                                    Report file: {report.filename}
                                </p>

                                <a
                                    href={report.downloadUrl}
                                    download={report.filename}
                                    className="inline-flex items-center justify-center gap-2 rounded-lg bg-emerald-600 px-5 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-emerald-700"
                                >

                                    <FileDown size={18} />

                                    Download PDF

                                </a>

                            </div>

                        </div>

                    ))}

                </div>

            </div>


            {/* SECTION 5: REPORT COVERAGE */}

            <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">

                <div className="flex items-center gap-3">

                    <div className="rounded-lg bg-purple-100 p-2">

                        <BookOpen
                            size={21}
                            className="text-purple-700"
                        />

                    </div>

                    <h2 className="text-lg font-semibold text-slate-800">
                        Report Coverage
                    </h2>

                </div>

                <p className="mt-2 text-sm text-slate-500">
                    The consolidated report combines the following
                    analytical components.
                </p>


                <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2">

                    {reportSections.map((section) => (

                        <div
                            key={section.title}
                            className={`flex items-center gap-3 rounded-lg border p-4 transition hover:shadow-sm ${section.theme}`}
                        >

                            <ShieldCheck size={19} />

                            <span className="text-sm font-medium">
                                {section.title}
                            </span>

                        </div>

                    ))}

                </div>

            </div>


            {/* SECTION 6: DATA QUALITY NOTICE */}

            <div className="rounded-xl border border-amber-200 bg-amber-50 p-6 shadow-sm">

                <div className="flex items-start gap-3">

                    <div className="rounded-lg bg-amber-100 p-2">

                        <AlertTriangle
                            size={22}
                            className="text-amber-700"
                        />

                    </div>

                    <div>

                        <h2 className="font-semibold text-amber-900">
                            Data Quality and Forecast Limitations
                        </h2>

                        <p className="mt-2 text-sm leading-6 text-amber-900">
                            The selected World Bank observations have
                            Unclassified status. Forecasts are experimental
                            statistical benchmarks rather than official
                            economic projections. Historical risk
                            classifications use provisional analytical
                            thresholds.
                        </p>

                    </div>

                </div>

            </div>

        </div>

    )

}


export default Reports
