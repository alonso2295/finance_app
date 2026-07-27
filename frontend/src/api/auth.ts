import { apiClient } from './client'
import type { User } from '../types/user'

export interface SignupPayload {
  username: string
  email: string
  password: string
}

export interface LoginPayload {
  identifier: string
  password: string
}

export interface ChangePasswordPayload {
  current_password: string
  new_password: string
}

export const authApi = {
  signup: (payload: SignupPayload) => apiClient.post<User>('/auth/signup', payload),
  login: (payload: LoginPayload) => apiClient.post<User>('/auth/login', payload),
  logout: () => apiClient.post<void>('/auth/logout'),
  me: () => apiClient.get<User>('/auth/me'),
  changePassword: (payload: ChangePasswordPayload) =>
    apiClient.post<void>('/auth/change-password', payload),
}
