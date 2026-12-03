// Shared 'Buy' action: opens the guided builder for a design (names are asked on its first step).
// Used by design cards (Buy ₹price), the design page and the Finder. Payment happens when the invitation is published.

/* Buy → the guided builder. Step 1 asks for the names; the private draft is created when the customer presses Next. */
export function openCreate(d, prefill = {}) {
  window.nyTrack?.('design_select', { d: d.id });                                   // counted privately (see /privacy)
  const q = new URLSearchParams({ new: d.id }); if (prefill.a) q.set('a', prefill.a); if (prefill.b) q.set('b', prefill.b);
  location.href = `/build#${q}`;
}
