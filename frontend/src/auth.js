export const API = 'http://127.0.0.1:5000'

export function getToken() {
  return localStorage.getItem('aios_token') || ''
}

export function authHeaders() {
  const t = getToken()
  return t ? { Authorization: `Bearer ${t}` } : {}
}

export function saveAuth(token, user) {
  if (token) localStorage.setItem('aios_token', token)
  localStorage.setItem('aios_user', JSON.stringify(user))
}

export function clearAuth() {
  localStorage.removeItem('aios_token')
  localStorage.removeItem('aios_user')
}
