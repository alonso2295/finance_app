export interface Transaction {
  id: string
  category_id: string
  amount: string
  description: string | null
  transaction_date: string
  financial_month: number
  financial_year: number
  created_at: string
  updated_at: string
}

export interface TransactionInput {
  category_id: string
  amount: number
  description?: string | null
  transaction_date: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

export interface TransactionFilters {
  start_date?: string
  end_date?: string
  category_id?: string
}
