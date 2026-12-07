import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { beforeEach, describe, expect, it, vi } from 'vitest'

import App from './App'

// Replace the API client: these tests check the page, not the backend
const { GET, POST } = vi.hoisted(() => ({ GET: vi.fn(), POST: vi.fn() }))
vi.mock('./api/client', () => ({ api: { GET, POST } }))

const signedInAs = (username: string) =>
  GET.mockResolvedValue({ data: { id: 1, username, is_admin: false }, response: { status: 200 } })
const signedOut = () => GET.mockResolvedValue({ data: undefined, response: { status: 401 } })

describe('App', () => {
  beforeEach(() => {
    GET.mockReset()
    POST.mockReset()
  })

  it('shows the sign-in form when nobody is signed in', async () => {
    signedOut()
    render(<App />)
    expect(await screen.findByRole('button', { name: 'Sign in' })).toBeInTheDocument()
    expect(GET).toHaveBeenCalledWith('/api/me')
  })

  it('shows the title and who is signed in', async () => {
    signedInAs('anna')
    render(<App />)
    expect(await screen.findByText('Signed in as anna')).toBeInTheDocument()
    expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent('AI Coding Workshop')
  })

  it('links to the GitHub repository in a new tab', async () => {
    signedInAs('anna')
    render(<App />)
    const link = await screen.findByRole('link', { name: 'View the code on GitHub' })
    expect(link).toHaveAttribute('href', 'https://github.com/krinya/ai-coding-workshop')
    expect(link).toHaveAttribute('target', '_blank')
  })

  it('signs out', async () => {
    signedInAs('anna')
    POST.mockResolvedValue({ response: { status: 204 } })
    render(<App />)

    await userEvent.click(await screen.findByRole('button', { name: 'Sign out' }))

    expect(POST).toHaveBeenCalledWith('/api/logout')
    expect(await screen.findByRole('button', { name: 'Sign in' })).toBeInTheDocument()
  })
})
