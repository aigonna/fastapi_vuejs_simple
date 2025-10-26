export interface Hero {
    id: number
    name: string
    age?: number
    secret_name: string
}

export interface HeroCreate {
    name: string
    age?: number
    secret_name: string
}

export interface HeroUpdate {
    name?: string
    age?: number
    secret_name?: string
}

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'
const JSON_HEADERS = { 'Content-Type': 'application/json' }

export async function listHeroes(): Promise<Hero[]> {
  const res = await fetch(`${API_BASE}/heroes/`)
  if (!res.ok) throw new Error('Failed to fetch heroes')
  return res.json()
}

export async function createHero(payload: HeroCreate): Promise<Hero> {
  const res = await fetch(`${API_BASE}/heroes/`, {
    method: 'POST',
    headers: JSON_HEADERS,
    body: JSON.stringify(payload),
  })
  if (!res.ok) throw new Error('Failed to create hero')
  return res.json()
}

export async function updateHero(id: number, payload: HeroUpdate): Promise<Hero> {
  const res = await fetch(`${API_BASE}/heroes/${id}`, {
    method: 'PUT',
    headers: JSON_HEADERS,
    body: JSON.stringify(payload),
  })
  if (!res.ok) throw new Error('Failed to update hero')
  return res.json()
}


export async function removeHero(id: number): Promise<void> {
  const res = await fetch(`${API_BASE}/heroes/${id}`, {
    method: 'DELETE',
  })
  if (!res.ok) throw new Error('Failed to remove hero')
}
