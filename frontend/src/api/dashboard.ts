import { apiClient } from './client'
import type { DashboardData } from '../types/dashboard'

export const dashboardApi = {
  get: (financialMonth: number, financialYear: number) =>
    apiClient.get<DashboardData>(
      `/dashboard?financial_month=${financialMonth}&financial_year=${financialYear}`,
    ),
}
