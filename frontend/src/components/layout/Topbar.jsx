
import {
    CalendarDays,
    Bell,
    Search,
} from 'lucide-react'

function Topbar() {
    return (
        <header className="flex h-20 items-center justify-between border-b border-slate-200 bg-white px-8">

            {/* Left section */}
            <div>
                <h2 className="text-lg font-semibold text-slate-800">
                    Economic Intelligence
                </h2>

                <p className="text-xs text-slate-500">
                    Ghana Macroeconomic Monitoring Platform
                </p>
            </div>

            {/* Right section */}
            <div className="flex items-center gap-6">

                {/* Search */}
                <button className="text-slate-500 hover:text-blue-600">
                    <Search size={20} />
                </button>

                {/* Reporting period */}
                <div className="flex items-center gap-2 rounded-lg border border-slate-200 px-3 py-2">

                    <CalendarDays size={17} className="text-slate-500" />

                    <span className="text-sm text-slate-600">
                        2025 Reporting Period
                    </span>

                </div>

                {/* Notifications */}
                <button className="relative text-slate-500 hover:text-blue-600">
                    <Bell size={20} />

                    <span className="absolute -right-1 -top-1 h-2 w-2 rounded-full bg-red-500"></span>
                </button>

                {/* User profile */}
                <div className="flex items-center gap-3 border-l border-slate-200 pl-5">

                    <div className="flex h-9 w-9 items-center justify-center rounded-full bg-blue-100 text-sm font-semibold text-blue-700">
                        GA
                    </div>

                    <div>
                        <p className="text-sm font-semibold text-slate-700">
                            Economic Analyst
                        </p>

                        <p className="text-xs text-slate-500">
                            Administrator
                        </p>
                    </div>

                </div>

            </div>

        </header>
    )
}

export default Topbar
