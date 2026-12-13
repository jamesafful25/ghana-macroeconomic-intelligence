

import { NavLink } from 'react-router-dom'

import {
    LayoutDashboard,
    BarChart3,
    TrendingUp,
    Activity,
    DollarSign,
    ShieldAlert,
    AlertTriangle,
    FileText,
} from 'lucide-react'


function Sidebar() {

    const navigationItems = [
        {
            name: 'Dashboard',
            path: '/dashboard',
            icon: LayoutDashboard,
        },
        {
            name: 'Economic Indicators',
            path: '/indicators',
            icon: BarChart3,
        },
        {
            name: 'GDP Analysis',
            path: '/gdp-analysis',
            icon: TrendingUp,
        },
        {
            name: 'Inflation Analysis',
            path: '/inflation-analysis',
            icon: Activity,
        },
        {
            name: 'Exchange Rate',
            path: '/exchange-rate',
            icon: DollarSign,
        },
        {
            name: 'Risk Analysis',
            path: '/risk-analysis',
            icon: ShieldAlert,
        },
        {
            name: 'Anomaly Detection',
            path: '/anomaly-detection',
            icon: AlertTriangle,
        },
        {
            name: 'Reports',
            path: '/reports',
            icon: FileText,
        },
    ]


    return (

        <aside className="flex min-h-screen w-64 flex-col bg-slate-900 text-white">

            {/* Application identity */}

            <div className="border-b border-slate-700 px-6 py-6">

                <h1 className="text-lg font-bold tracking-wide">
                    GHANA ECONOMIC
                </h1>

                <p className="mt-1 text-xs text-slate-400">
                    INTELLIGENCE SYSTEM
                </p>

            </div>


            {/* Navigation menu */}

            <nav className="flex-1 px-4 py-6">

                <p className="mb-4 px-3 text-xs font-semibold uppercase tracking-wider text-slate-400">
                    Main Menu
                </p>

                <div className="space-y-2">

                    {navigationItems.map((item) => {

                        const Icon = item.icon

                        return (

                            <NavLink
                                key={item.path}
                                to={item.path}
                                className={({ isActive }) =>
                                    `flex w-full items-center gap-3 rounded-lg px-3 py-3 text-left text-sm transition-colors ${isActive
                                        ? 'bg-blue-600 text-white'
                                        : 'text-slate-300 hover:bg-slate-800 hover:text-white'
                                    }`
                                }
                            >

                                <Icon size={19} />

                                <span>{item.name}</span>

                            </NavLink>

                        )

                    })}

                </div>

            </nav>


            {/* Footer */}

            <div className="border-t border-slate-700 px-6 py-5">

                <p className="text-xs text-slate-400">
                    Ghana Macroeconomic Intelligence
                </p>

                <p className="mt-1 text-xs text-slate-500">
                    Version 1.0
                </p>

            </div>

        </aside>

    )

}


export default Sidebar
