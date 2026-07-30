export interface DashboardSummary {
  total_income: string
  total_expenses: string
  balance: string
}

export interface PeriodSummary {
  total_income: string
  total_expenses: string
}

export interface TopExpenseCategory {
  category_name: string
  amount: string
}

export interface DashboardKpis {
  expense_change_percentage: string | null
  top_expense_category_current_month: TopExpenseCategory | null
  top_expense_category_previous_month: TopExpenseCategory | null
}

export interface CategoryBreakdown {
  category_id: string
  category_name: string
  color: string | null
  total: string
}

export interface MonthlyEvolution {
  financial_month: number
  financial_year: number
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
  period_summary: PeriodSummary
  expenses_by_category: CategoryBreakdown[]
  monthly_evolution: MonthlyEvolution[]
  recent_transactions: RecentTransaction[]
  kpis: DashboardKpis
}
