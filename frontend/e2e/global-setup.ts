// Runs once before the browser tests: creates (or resets) the user they sign in as, with a fresh
// random password. The tests read it from process.env.E2E_PASSWORD.
import { execFileSync } from 'node:child_process'
import { randomBytes } from 'node:crypto'
import { fileURLToPath } from 'node:url'

export default function globalSetup() {
  const password = randomBytes(18).toString('base64url')
  execFileSync('uv', ['run', 'python', '-m', 'scripts.seed_e2e_user'], {
    cwd: fileURLToPath(new URL('../../backend', import.meta.url)),
    env: { ...process.env, E2E_PASSWORD: password },
    stdio: 'inherit',
  })
  process.env.E2E_PASSWORD = password
}
