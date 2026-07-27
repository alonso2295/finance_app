import type { CategoryBreakdown } from '../../types/dashboard'
import { CATEGORICAL_PALETTE, CHART_INK } from './palette'
import { EmptyState } from '../EmptyState'

const MAX_SLOTS = 7

interface ChartItem {
  name: string
  total: number
  color: string
}

function buildChartItems(data: CategoryBreakdown[]): ChartItem[] {
  const parsed = data.map((d) => ({ name: d.category_name, total: Number(d.total) }))

  if (parsed.length <= MAX_SLOTS) {
    return parsed.map((item, index) => ({ ...item, color: CATEGORICAL_PALETTE[index] }))
  }

  const top = parsed.slice(0, MAX_SLOTS)
  const restTotal = parsed.slice(MAX_SLOTS).reduce((sum, item) => sum + item.total, 0)
  return [
    ...top.map((item, index) => ({ ...item, color: CATEGORICAL_PALETTE[index] })),
    { name: 'Otros', total: restTotal, color: CATEGORICAL_PALETTE[7] },
  ]
}

const currencyFormatter = new Intl.NumberFormat('es-PE', { style: 'currency', currency: 'PEN' })

export function CategoryBarChart({ data }: { data: CategoryBreakdown[] }) {
  if (data.length === 0) {
    return <EmptyState message="No hay gastos registrados para este período." />
  }

  const items = buildChartItems(data)
  const max = Math.max(...items.map((i) => i.total), 1)

  return (
    <div className="flex flex-col gap-3" role="img" aria-label="Gastos por categoría">
      {items.map((item) => (
        <div key={item.name} className="flex items-center gap-3">
          <span className="w-24 shrink-0 truncate text-sm" style={{ color: CHART_INK.secondary }}>
            {item.name}
          </span>
          <div className="flex-1 rounded" style={{ backgroundColor: CHART_INK.grid }}>
            <div
              className="h-4 rounded"
              style={{
                width: `${(item.total / max) * 100}%`,
                backgroundColor: item.color,
                minWidth: item.total > 0 ? '4px' : '0',
              }}
              title={`${item.name}: ${currencyFormatter.format(item.total)}`}
            />
          </div>
          <span className="w-20 shrink-0 text-right text-sm tabular-nums" style={{ color: CHART_INK.primary }}>
            {currencyFormatter.format(item.total)}
          </span>
        </div>
      ))}
    </div>
  )
}
