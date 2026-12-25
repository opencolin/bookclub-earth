import { auth, runs } from '@trigger.dev/sdk';

// The token covers one run only, so a visitor can follow nobody else's book.
// Every way a run can end without a result. One that timed out, expired, or waits for a task that was never deployed must not look busy.
const ENDED = ['FAILED', 'CANCELED', 'CRASHED', 'SYSTEM_FAILURE', 'TIMED_OUT', 'EXPIRED', 'PENDING_VERSION'];
export async function POST(request) {
  const h = { headers: { 'Cache-Control': 'no-store' } };
  const { run, token } = (await request.json().catch(() => null)) ?? {};
  if (typeof token !== 'string' || !/^run_[a-z0-9]+$/i.test(run ?? '')) return Response.json({ state: 'failed' }, { status: 400, ...h });
  try {
    const r = await auth.withAuth({ accessToken: token }, () => runs.retrieve(run));
    if (r.isSuccess) { const o = { ...r.output }; if (o.book) { const { src, ...b } = o.book; o.book = b; } return Response.json(o, h); }
    if (r.isFailed || r.isCancelled || ENDED.includes(r.status)) return Response.json({ state: 'failed' }, h);
    return Response.json({ state: 'working', stage: r.metadata?.stage ?? 'Waiting for the mapmaker' }, h);
  } catch (e) {
    console.error(e);
    // A token that is refused will be refused again, so say it is over instead of leaving the visitor waiting.
    if (e?.status === 401 || e?.status === 403) return Response.json({ state: 'failed' }, h);
    return Response.json({ state: 'unknown' }, { status: 502, ...h });
  }
}
