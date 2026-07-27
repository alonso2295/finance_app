import { apiClient } from './client'
import type { PaginatedResponse, Transaction, TransactionFilters, TransactionInput } from '../types/transaction'

export type TransactionResource = 'expenses' | 'incomes'

function buildQuery(filters: TransactionFilters, page: number, pageSize: number): string {
  const params = new URLSearchParams()
  if (filters.financial_month) params.set('financial_month', String(filters.financial_month))
  if (filters.financial_year) params.set('financial_year', String(filters.financial_year))
  if (filters.category_id) params.set('category_id', filters.category_id)
  params.set('page', String(page))
  params.set('page_size', String(pageSize))
  return params.toString()
}

export function createTransactionsApi(resource: TransactionResource) {
  return {
    list: (filters: TransactionFilters, page = 1, pageSize = 20) =>
      apiClient.get<PaginatedResponse<Transaction>>(
        `/${resource}?${buildQuery(filters, page, pageSize)}`,
      ),
    create: (payload: TransactionInput) => apiClient.post<Transaction>(`/${resource}`, payload),
    update: (id: string, payload: TransactionInput) =>
      apiClient.put<Transaction>(`/${resource}/${id}`, payload),
    remove: (id: string) => apiClient.delete<void>(`/${resource}/${id}`),
  }
}
