import { apiClient } from './client'
import type { DashboardData } from '../types/dashboard'

export const dashboardApi = {
  get: (startDate: string, endDate: string) =>
    apiClient.get<DashboardData>(
      `/dashboard?start_date=${startDate}&end_date=${endDate}`,
    ),
}
