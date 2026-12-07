import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { beforeEach, describe, expect, it, vi } from 'vitest'

import LoginForm from './LoginForm'

// Replace the API client: these tests check the form, not the backend
const { POST } = vi.hoisted(() => ({ POST: vi.fn() }))
vi.mock('./api/client', () => ({ api: { POST } }))

const anna = { id: 1, username: 'anna', is_admin: false }

async function signIn(username: string, password: string) {
  const user = userEvent.setup()
  await user.type(screen.getByLabelText('Username'), username)
  await user.type(screen.getByLabelText('Password'), password)
  await user.click(screen.getByRole('button', { name: 'Sign in' }))
}

describe('LoginForm', () => {
  beforeEach(() => {
    POST.mockReset()
  })

  it('sends the username and password, then reports the signed-in user', async () => {
    POST.mockResolvedValue({ data: anna, response: { status: 200 } })
    const onSignedIn = vi.fn()
    render(<LoginForm onSignedIn={onSignedIn} />)

    await signIn('anna', 'correct horse')

    expect(POST).toHaveBeenCalledWith('/api/login', {
      body: { username: 'anna', password: 'correct horse' },
    })
    expect(onSignedIn).toHaveBeenCalledWith(anna)
  })

  it('shows an error for a wrong username or password', async () => {
    POST.mockResolvedValue({ data: undefined, response: { status: 401 } })
    const onSignedIn = vi.fn()
    render(<LoginForm onSignedIn={onSignedIn} />)

    await signIn('anna', 'wrong')

    expect(await screen.findByRole('alert')).toHaveTextContent('Wrong username or password')
    expect(onSignedIn).not.toHaveBeenCalled()
  })
})
