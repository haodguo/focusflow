export function useAuth() {
  const token = useState<string | null>('token', () => {
    if (import.meta.client) {
      return localStorage.getItem('token')
    }
    return null
  })

  function setToken(newToken: string) {
    token.value = newToken
    if (import.meta.client) {
      localStorage.setItem('token', newToken)
    }
  }

  function clearToken() {
    token.value = null
    if (import.meta.client) {
      localStorage.removeItem('token')
    }
  }

  function isAuthenticated() {
    return !!token.value
  }

  return {
    token,
    setToken,
    clearToken,
    isAuthenticated,
  }
}
