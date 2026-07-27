import { apiClient } from './client'
import type { Category, CategoryInput } from '../types/category'

export const categoriesApi = {
  list: () => apiClient.get<Category[]>('/categories'),
  create: (payload: CategoryInput) => apiClient.post<Category>('/categories', payload),
  update: (id: string, payload: Omit<CategoryInput, 'type'>) =>
    apiClient.put<Category>(`/categories/${id}`, payload),
  remove: (id: string) => apiClient.delete<void>(`/categories/${id}`),
}
