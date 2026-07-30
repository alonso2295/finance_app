import type { MonthlyEvolution } from '../../types/dashboard'
import { CHART_INK, EXPENSE_COLOR, INCOME_COLOR } from './palette'

const MONTH_SHORT = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']

const WIDTH = 640
const HEIGHT = 220
const PADDING = { top: 16, right: 16, bottom: 28, left: 48 }

const currencyFormatter = new Intl.NumberFormat('es-PE', { style: 'currency', currency: 'PEN', maximumFractionDigits: 0 })

function xForIndex(index: number, count: number): number {
  const plotWidth = WIDTH - PADDING.left - PADDING.right
  if (count <= 1) return PADDING.left + plotWidth / 2
  return PADDING.left + (index / (count - 1)) * plotWidth
}

function buildPath(values: number[], max: number): string {
  const plotHeight = HEIGHT - PADDING.top - PADDING.bottom
  return values
    .map((value, index) => {
      const x = xForIndex(index, values.length)
      const y = PADDING.top + plotHeight - (max === 0 ? 0 : (value / max) * plotHeight)
      return `${index === 0 ? 'M' : 'L'} ${x.toFixed(1)} ${y.toFixed(1)}`
    })
    .join(' ')
}

export function MonthlyLineChart({ data }: { data: MonthlyEvolution[] }) {
  const income = data.map((d) => Number(d.total_income))
  const expenses = data.map((d) => Number(d.total_expenses))
  const max = Math.max(...income, ...expenses, 1)

  const plotHeight = HEIGHT - PADDING.top - PADDING.bottom
  const gridLines = 4

  return (
    <div>
      <svg
        viewBox={`0 0 ${WIDTH} ${HEIGHT}`}
        role="img"
        aria-label="Evolución mensual de ingresos y gastos"
        className="w-full"
      >
        {Array.from({ length: gridLines + 1 }, (_, i) => {
          const y = PADDING.top + (plotHeight / gridLines) * i
          const value = max - (max / gridLines) * i
          return (
            <g key={i}>
              <line x1={PADDING.left} y1={y} x2={WIDTH - PADDING.right} y2={y} stroke={CHART_INK.grid} strokeWidth={1} />
              <text x={PADDING.left - 8} y={y + 4} textAnchor="end" fontSize={10} fill={CHART_INK.muted}>
                {currencyFormatter.format(value)}
              </text>
            </g>
          )
        })}

        {data.map((item, index) => {
          const x = xForIndex(index, data.length)
          return (
            <text
              key={index}
              x={x}
              y={HEIGHT - 8}
              textAnchor="middle"
              fontSize={10}
              fill={CHART_INK.muted}
            >
              {`${MONTH_SHORT[item.financial_month - 1]} ${String(item.financial_year).slice(-2)}`}
            </text>
          )
        })}

        <path d={buildPath(income, max)} fill="none" stroke={INCOME_COLOR} strokeWidth={2} />
        <path d={buildPath(expenses, max)} fill="none" stroke={EXPENSE_COLOR} strokeWidth={2} />

        {income.map((value, index) => {
          const x = xForIndex(index, income.length)
          const y = PADDING.top + plotHeight - (max === 0 ? 0 : (value / max) * plotHeight)
          return (
            <circle key={`i-${index}`} cx={x} cy={y} r={3} fill={INCOME_COLOR}>
              <title>{`${MONTH_SHORT[data[index].financial_month - 1]} ${data[index].financial_year}: ${currencyFormatter.format(value)} de ingresos`}</title>
            </circle>
          )
        })}
        {expenses.map((value, index) => {
          const x = xForIndex(index, expenses.length)
          const y = PADDING.top + plotHeight - (max === 0 ? 0 : (value / max) * plotHeight)
          return (
            <circle key={`e-${index}`} cx={x} cy={y} r={3} fill={EXPENSE_COLOR}>
              <title>{`${MONTH_SHORT[data[index].financial_month - 1]} ${data[index].financial_year}: ${currencyFormatter.format(value)} de gastos`}</title>
            </circle>
          )
        })}
      </svg>

      <div className="mt-2 flex justify-center gap-6 text-sm" style={{ color: CHART_INK.secondary }}>
        <span className="flex items-center gap-2">
          <span className="inline-block h-2 w-2 rounded-full" style={{ backgroundColor: INCOME_COLOR }} />
          Ingresos
        </span>
        <span className="flex items-center gap-2">
          <span className="inline-block h-2 w-2 rounded-full" style={{ backgroundColor: EXPENSE_COLOR }} />
          Gastos
        </span>
      </div>
    </div>
  )
}
