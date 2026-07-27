import { NavLink, Outlet } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const NAV_ITEMS = [
  { to: '/dashboard', label: 'Dashboard' },
  { to: '/gastos', label: 'Gastos' },
  { to: '/ingresos', label: 'Ingresos' },
  { to: '/categorias', label: 'Categorías' },
  { to: '/configuracion', label: 'Configuración' },
]

const sidebarLinkClass = ({ isActive }: { isActive: boolean }) =>
  `rounded-lg px-3 py-2 text-sm font-medium transition-colors ${
    isActive ? 'bg-primary text-white' : 'text-gray-700 hover:bg-gray-100'
  }`

const bottomNavLinkClass = ({ isActive }: { isActive: boolean }) =>
  `flex flex-1 flex-col items-center gap-0.5 rounded-lg px-1 py-1.5 text-center text-[11px] font-medium leading-tight transition-colors ${
    isActive ? 'text-primary' : 'text-gray-500 hover:text-gray-900'
  }`

export function AppLayout() {
  const { user, logout } = useAuth()

  return (
    <div className="flex min-h-screen flex-col md:flex-row">
      <header className="flex items-center justify-between border-b border-gray-200 px-4 py-3 md:hidden">
        <span className="text-lg font-medium text-gray-900">Finance Tracker</span>
      </header>

      <aside className="hidden w-56 shrink-0 border-r border-gray-200 p-4 md:flex md:flex-col md:gap-1">
        <span className="mb-4 px-3 text-lg font-medium text-gray-900">Finance Tracker</span>
        {NAV_ITEMS.map((item) => (
          <NavLink key={item.to} to={item.to} className={sidebarLinkClass}>
            {item.label}
          </NavLink>
        ))}
        <div className="mt-auto px-3 pt-4 text-sm text-secondary">
          <p className="truncate">{user?.username}</p>
          <button type="button" onClick={() => void logout()} className="text-primary hover:underline">
            Cerrar sesión
          </button>
        </div>
      </aside>

      <main className="flex-1 overflow-y-auto p-4 pb-20 md:pb-4">
        <Outlet />
      </main>

      <nav className="fixed inset-x-0 bottom-0 flex border-t border-gray-200 bg-white px-1 py-1 md:hidden">
        {NAV_ITEMS.map((item) => (
          <NavLink key={item.to} to={item.to} className={bottomNavLinkClass}>
            {item.label}
          </NavLink>
        ))}
      </nav>
    </div>
  )
}
