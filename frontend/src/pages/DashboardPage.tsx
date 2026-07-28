import { useEffect, useState } from 'react'
import { Button } from '../components/Button'
import { Card } from '../components/Card'
import { Select } from '../components/Select'
import { StatCard } from '../components/StatCard'
import { EmptyState } from '../components/EmptyState'
import { PageLoader } from '../components/PageLoader'
import { CategoryBarChart } from '../components/charts/CategoryBarChart'
import { MonthlyLineChart } from '../components/charts/MonthlyLineChart'
import { dashboardApi } from '../api/dashboard'
import { reportsApi } from '../api/reports'
import { ApiError } from '../api/client'
import { useToast } from '../context/ToastContext'
import type { DashboardData } from '../types/dashboard'

const MONTH_NAMES = [
  'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
  'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre',
]

const currencyFormatter = new Intl.NumberFormat('es-PE', { style: 'currency', currency: 'PEN' })

export function DashboardPage() {
  const now = new Date()
  const [month, setMonth] = useState(now.getMonth() + 1)
  const [year, setYear] = useState(now.getFullYear())
  const [data, setData] = useState<DashboardData | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [loadError, setLoadError] = useState<string | null>(null)
  const [isDownloading, setIsDownloading] = useState(false)
  const { showToast } = useToast()

  useEffect(() => {
    setIsLoading(true)
    setLoadError(null)
    dashboardApi
      .get(month, year)
      .then(setData)
      .catch((err) => {
        setLoadError(err instanceof ApiError ? err.message : 'No fue posible cargar el dashboard.')
      })
      .finally(() => setIsLoading(false))
  }, [month, year])

  const handleDownloadReport = async () => {
    setIsDownloading(true)
    try {
      await reportsApi.downloadFinancialSummary()
      showToast('Reporte descargado correctamente.', 'success')
    } catch (err) {
      showToast(err instanceof ApiError ? err.message : 'No fue posible generar el reporte.', 'error')
    } finally {
      setIsDownloading(false)
    }
  }

  return (
    <div className="flex flex-col gap-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h1 className="text-xl font-medium text-gray-900">Dashboard</h1>
        <div className="flex flex-wrap items-end gap-3">
          <Select label="Mes" name="month" value={month} onChange={(e) => setMonth(Number(e.target.value))}>
            {MONTH_NAMES.map((name, index) => (
              <option key={name} value={index + 1}>
                {name}
              </option>
            ))}
          </Select>
          <Select label="Año" name="year" value={year} onChange={(e) => setYear(Number(e.target.value))}>
            {Array.from({ length: 6 }, (_, i) => now.getFullYear() - 3 + i).map((y) => (
              <option key={y} value={y}>
                {y}
              </option>
            ))}
          </Select>
          <Button variant="secondary" isLoading={isDownloading} onClick={handleDownloadReport}>
            Descargar reporte
          </Button>
        </div>
      </div>

      {isLoading && <PageLoader />}
      {loadError && <p className="text-danger">{loadError}</p>}

      {data && (
        <>
          <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
            <StatCard label="Ingresos del mes" value={currencyFormatter.format(Number(data.summary.total_income))} tone="positive" />
            <StatCard label="Gastos del mes" value={currencyFormatter.format(Number(data.summary.total_expenses))} tone="negative" />
            <StatCard
              label="Balance"
              value={currencyFormatter.format(Number(data.summary.balance))}
              tone={Number(data.summary.balance) >= 0 ? 'positive' : 'negative'}
            />
          </div>

          <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
            <Card>
              <h2 className="mb-4 text-base font-medium text-gray-900">Gastos por categoría</h2>
              <CategoryBarChart data={data.expenses_by_category} />
            </Card>

            <Card>
              <h2 className="mb-4 text-base font-medium text-gray-900">Evolución mensual ({year})</h2>
              <MonthlyLineChart data={data.monthly_evolution} />
            </Card>
          </div>

          <Card>
            <h2 className="mb-4 text-base font-medium text-gray-900">Últimos movimientos</h2>
            {data.recent_transactions.length === 0 ? (
              <EmptyState message="No existen movimientos registrados." />
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full min-w-[480px] text-left text-sm">
                  <thead className="text-secondary">
                    <tr>
                      <th className="px-2 py-2 font-medium">Fecha</th>
                      <th className="px-2 py-2 font-medium">Tipo</th>
                      <th className="px-2 py-2 font-medium">Categoría</th>
                      <th className="px-2 py-2 font-medium">Descripción</th>
                      <th className="px-2 py-2 font-medium">Monto</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-gray-100">
                    {data.recent_transactions.map((item) => (
                      <tr key={item.id}>
                        <td className="px-2 py-2 text-gray-900">{item.transaction_date}</td>
                        <td className="px-2 py-2">
                          <span className={item.type === 'INCOME' ? 'text-success' : 'text-danger'}>
                            {item.type === 'INCOME' ? 'Ingreso' : 'Gasto'}
                          </span>
                        </td>
                        <td className="px-2 py-2 text-secondary">{item.category_name}</td>
                        <td className="px-2 py-2 text-secondary">{item.description ?? '—'}</td>
                        <td className="px-2 py-2 text-gray-900 tabular-nums">
                          {currencyFormatter.format(Number(item.amount))}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </Card>
        </>
      )}
    </div>
  )
}
