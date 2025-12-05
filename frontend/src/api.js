const API_BASE = import.meta.env.VITE_API_BASE || 'http://backend:5000'

export async function fetchJSON(path, opts) {
  const res = await fetch(API_BASE + path, Object.assign({
    headers: { 'Content-Type':'application/json' },
    credentials: 'include'
  }, opts))
  if (!res.ok) throw res
  return res.json()
}

export const getNews = () => fetchJSON('/api/news')
export const getNewsItem = (id) => fetchJSON(`/api/news/${id}`)
export const createNews = (payload) => fetchJSON('/api/news', { method: 'POST', body: JSON.stringify(payload) })
export const updateNews = (id, payload) => fetchJSON(`/api/news/${id}`, { method: 'PUT', body: JSON.stringify(payload) })
export const deleteNews = (id) => fetchJSON(`/api/news/${id}`, { method: 'DELETE' })
export const register = (u) => fetchJSON('/register', { method: 'POST', body: JSON.stringify(u) })
export const login = (u) => fetchJSON('/login', { method: 'POST', body: JSON.stringify(u) })
export const logout = () => fetchJSON('/logout', { method: 'POST' })
