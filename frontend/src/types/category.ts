export type CategoryType = 'INCOME' | 'EXPENSE'

export interface Category {
  id: string
  name: string
  type: CategoryType
  color: string | null
  icon: string | null
  created_at: string
  updated_at: string
}

export interface CategoryInput {
  name: string
  type: CategoryType
  color?: string | null
  icon?: string | null
}
