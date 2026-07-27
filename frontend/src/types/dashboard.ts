export interface DashboardSummary {
  total_income: string
  total_expenses: string
  balance: string
}

export interface CategoryBreakdown {
  category_id: string
  category_name: string
  color: string | null
  total: string
}

export interface MonthlyEvolution {
  financial_month: number
  total_income: string
  total_expenses: string
}

export interface RecentTransaction {
  id: string
  type: 'INCOME' | 'EXPENSE'
  category_name: string
  amount: string
  description: string | null
  transaction_date: string
}

export interface DashboardData {
  summary: DashboardSummary
  expenses_by_category: CategoryBreakdown[]
  monthly_evolution: MonthlyEvolution[]
  recent_transactions: RecentTransaction[]
}
