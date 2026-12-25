import { defineConfig } from '@trigger.dev/sdk';

export default defineConfig({
  // Paste your project ref from Trigger.dev > Project settings. It is not a secret.
  project: 'proj_REPLACE_ME',
  dirs: ['./trigger'],
  maxDuration: 900,
  retries: { enabledInDev: false, default: { maxAttempts: 2, minTimeoutInMs: 5000, maxTimeoutInMs: 30000, factor: 2, randomize: true } },
});
