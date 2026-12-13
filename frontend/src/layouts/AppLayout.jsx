import { Outlet } from 'react-router-dom'

import Sidebar from '../components/layout/Sidebar'
import Topbar from '../components/layout/Topbar'


function AppLayout() {

    return (

        <div className="flex min-h-screen bg-slate-100">

            <Sidebar />

            <div className="min-w-0 flex-1">

                <Topbar />

                <main className="min-w-0 p-8">

                    <Outlet />

                </main>

            </div>

        </div>

    )

}


export default AppLayout