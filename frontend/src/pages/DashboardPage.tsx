import { useEffect, useState } from 'react'
import { Button } from '../components/Button'
import { Card } from '../components/Card'
import { Input } from '../components/Input'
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

const currencyFormatter = new Intl.NumberFormat('es-PE', { style: 'currency', currency: 'PEN' })
const percentFormatter = new Intl.NumberFormat('es-PE', { maximumFractionDigits: 1, signDisplay: 'exceptZero' })

const DEFAULT_RANGE_MONTHS = 6

function defaultStartDate() {
  const now = new Date()
  return new Date(now.getFullYear(), now.getMonth() - (DEFAULT_RANGE_MONTHS - 1), 1)
    .toISOString()
    .slice(0, 10)
}

function today() {
  return new Date().toISOString().slice(0, 10)
}

export function DashboardPage() {
  const [startDate, setStartDate] = useState(defaultStartDate())
  const [endDate, setEndDate] = useState(today())
  const [data, setData] = useState<DashboardData | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [loadError, setLoadError] = useState<string | null>(null)
  const [isDownloading, setIsDownloading] = useState(false)
  const { showToast } = useToast()

  const isRangeValid = Boolean(startDate) && Boolean(endDate) && startDate <= endDate

  useEffect(() => {
    if (!isRangeValid) return
    setIsLoading(true)
    setLoadError(null)
    dashboardApi
      .get(startDate, endDate)
      .then(setData)
      .catch((err) => {
        setLoadError(err instanceof ApiError ? err.message : 'No fue posible cargar el dashboard.')
      })
      .finally(() => setIsLoading(false))
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [startDate, endDate])

  const handleDownloadReport = async () => {
    if (!isRangeValid) return
    setIsDownloading(true)
    try {
      await reportsApi.downloadFinancialSummary(startDate, endDate)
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
          <Input
            label="Desde"
            name="start_date"
            type="date"
            value={startDate}
            onChange={(e) => setStartDate(e.target.value)}
          />
          <Input
            label="Hasta"
            name="end_date"
            type="date"
            value={endDate}
            onChange={(e) => setEndDate(e.target.value)}
          />
          <Button
            variant="secondary"
            isLoading={isDownloading}
            disabled={!isRangeValid}
            onClick={handleDownloadReport}
          >
            Descargar reporte
          </Button>
        </div>
      </div>

      {!isRangeValid && (
        <p className="text-danger">La fecha fin no puede ser anterior a la fecha de inicio.</p>
      )}
      {isRangeValid && isLoading && <PageLoader />}
      {isRangeValid && loadError && <p className="text-danger">{loadError}</p>}

      {data && (
        <>
          <div>
            <h2 className="mb-2 text-sm font-medium text-secondary">Mes actual</h2>
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
              <StatCard label="Ingresos del mes" value={currencyFormatter.format(Number(data.summary.total_income))} tone="positive" />
              <StatCard label="Gastos del mes" value={currencyFormatter.format(Number(data.summary.total_expenses))} tone="negative" />
              <StatCard
                label="Balance del mes"
                value={currencyFormatter.format(Number(data.summary.balance))}
                tone={Number(data.summary.balance) >= 0 ? 'positive' : 'negative'}
              />
            </div>
          </div>

          <div>
            <h2 className="mb-2 text-sm font-medium text-secondary">Período seleccionado</h2>
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
              <StatCard
                label="Ingresos del período"
                value={currencyFormatter.format(Number(data.period_summary.total_income))}
                tone="positive"
              />
              <StatCard
                label="Gastos del período"
                value={currencyFormatter.format(Number(data.period_summary.total_expenses))}
                tone="negative"
              />
            </div>
          </div>

          <div>
            <h2 className="mb-2 text-sm font-medium text-secondary">Indicadores</h2>
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
              <StatCard
                label="Variación de gastos vs. mes anterior"
                value={
                  data.kpis.expense_change_percentage === null
                    ? 'N/A'
                    : `${percentFormatter.format(Number(data.kpis.expense_change_percentage))}%`
                }
                tone={
                  data.kpis.expense_change_percentage === null
                    ? 'neutral'
                    : Number(data.kpis.expense_change_percentage) > 0
                      ? 'negative'
                      : 'positive'
                }
              />
              <StatCard
                label="Mayor gasto del mes actual"
                value={
                  data.kpis.top_expense_category_current_month
                    ? `${data.kpis.top_expense_category_current_month.category_name} · ${currencyFormatter.format(Number(data.kpis.top_expense_category_current_month.amount))}`
                    : 'Sin gastos registrados'
                }
              />
              <StatCard
                label="Mayor gasto del mes anterior"
                value={
                  data.kpis.top_expense_category_previous_month
                    ? `${data.kpis.top_expense_category_previous_month.category_name} · ${currencyFormatter.format(Number(data.kpis.top_expense_category_previous_month.amount))}`
                    : 'Sin gastos registrados'
                }
              />
            </div>
          </div>

          <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
            <Card>
              <h2 className="mb-4 text-base font-medium text-gray-900">Gastos por categoría</h2>
              <CategoryBarChart data={data.expenses_by_category} />
            </Card>

            <Card>
              <h2 className="mb-4 text-base font-medium text-gray-900">Evolución mensual</h2>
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
