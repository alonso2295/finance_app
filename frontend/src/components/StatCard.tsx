import { Card } from './Card'

interface StatCardProps {
  label: string
  value: string
  tone?: 'neutral' | 'positive' | 'negative'
}

const toneClass: Record<NonNullable<StatCardProps['tone']>, string> = {
  neutral: 'text-gray-900',
  positive: 'text-success',
  negative: 'text-danger',
}

export function StatCard({ label, value, tone = 'neutral' }: StatCardProps) {
  return (
    <Card>
      <p className="text-sm text-secondary">{label}</p>
      <p className={`mt-1 text-2xl font-medium tabular-nums ${toneClass[tone]}`}>{value}</p>
    </Card>
  )
}
