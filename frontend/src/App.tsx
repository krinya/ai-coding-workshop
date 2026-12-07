import { useEffect, useState } from 'react'

import { api, type User } from './api/client'
import LoginForm from './LoginForm'

const REPO_URL = 'https://github.com/krinya/ai-coding-workshop'

export default function App() {
  // undefined: still asking the backend; null: nobody is signed in
  const [user, setUser] = useState<User | null | undefined>(undefined)

  useEffect(() => {
    void api.GET('/api/me').then(({ data }) => setUser(data ?? null))
  }, [])

  async function signOut() {
    await api.POST('/api/logout')
    setUser(null)
  }

  if (user === undefined) return null
  if (user === null) return <LoginForm onSignedIn={setUser} />

  return (
    <div className="flex min-h-screen flex-col bg-slate-50">
      <header className="flex items-center justify-end gap-4 px-6 py-4 text-sm text-slate-600">
        <span>Signed in as {user.username}</span>
        <button
          type="button"
          onClick={signOut}
          className="rounded-lg border border-slate-300 px-3 py-1.5 font-medium text-slate-900 hover:bg-slate-100"
        >
          Sign out
        </button>
      </header>
      <main className="flex flex-1 flex-col items-center justify-center gap-6">
        <h1 className="text-4xl font-semibold tracking-tight text-slate-900">AI Coding Workshop</h1>
        <a
          href={REPO_URL}
          target="_blank"
          rel="noreferrer"
          className="rounded-lg bg-slate-900 px-4 py-2 text-sm font-medium text-white hover:bg-slate-700"
        >
          View the code on GitHub
        </a>
      </main>
    </div>
  )
}
