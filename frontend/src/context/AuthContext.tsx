import { createContext, useContext, useEffect, useState, type ReactNode } from 'react'
import { authApi, type LoginPayload, type SignupPayload } from '../api/auth'
import { ApiError } from '../api/client'
import type { User } from '../types/user'

interface AuthContextValue {
  user: User | null
  isLoading: boolean
  login: (payload: LoginPayload) => Promise<void>
  signup: (payload: SignupPayload) => Promise<void>
  logout: () => Promise<void>
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined)

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    authApi
      .me()
      .then(setUser)
      .catch((error) => {
        if (!(error instanceof ApiError) || error.status !== 401) {
          console.error(error)
        }
      })
      .finally(() => setIsLoading(false))
  }, [])

  async function login(payload: LoginPayload) {
    const loggedInUser = await authApi.login(payload)
    setUser(loggedInUser)
  }

  async function signup(payload: SignupPayload) {
    const newUser = await authApi.signup(payload)
    setUser(newUser)
  }

  async function logout() {
    await authApi.logout()
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ user, isLoading, login, signup, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) throw new Error('useAuth must be used within an AuthProvider')
  return context
}
