# NYOTLY — Payments (Razorpay)

Phase 4. The code is in `src/payments.ts`, the editor's Publish dialog is in `public/engine/editor.js`, and the database change is migration `20261211000019_orders_payments.sql` (applied 11 Dec 2026).

## How a payment works
1. The owner opens their private editing link and taps **Pay ₹499 & publish**.
2. `POST /api/manage/checkout` creates a Razorpay order. The amount comes from the design's price **on the server**.
3. Razorpay Checkout opens (UPI, cards, net banking, wallets).
4. `POST /api/manage/checkout/verify` checks the payment in three ways:
   - the Razorpay signature, using the key secret;
   - **Razorpay's own record** of the payment: the same order, amount and currency, and status `captured`;
   - if the payment is only `authorized`, the server captures it.
5. `mark_order_paid()` records the payment **once**. With live keys it also publishes the invitation (`payment_status = 'paid'`).
6. The safety net is `POST /api/razorpay/webhook` (signed with the webhook secret). If the customer closes the tab mid-payment, the webhook does the same checks and the same one-time recording.

The browser can never mark anything paid. Card, UPI and bank details never reach NYOTLY; only Razorpay's order and payment ids are stored.

## Modes
| Keys | Mode | What happens |
|---|---|---|
| none | off | The Publish dialog shows the email-to-publish option (as before). Checkout answers 503 `payments_off`. |
| `rzp_test_…` | test | Practice payments. The order is recorded as `test`. **The invitation is NOT published** and no sale is counted. |
| `rzp_live_…` | live | Real payments. The invitation is published and a `payment_success` analytics event is recorded (server-side). |

## Owner setup (values never go in chat or the repository)
Cloudflare → Workers & Pages → `nyotly` → Settings → Variables and Secrets → Add, Type **Secret**:
- `RAZORPAY_KEY_ID`
- `RAZORPAY_KEY_SECRET`
- `RAZORPAY_WEBHOOK_SECRET`: optional at first, recommended before going live.

Razorpay → Settings (or Developers) → Webhooks → Add:
- URL `https://nyotly.com/api/razorpay/webhook`;
- events `payment.captured`, `order.paid` and `payment.failed`;
- the same secret as `RAZORPAY_WEBHOOK_SECRET`.

Going live means replacing the test pair with the live pair, then adding a webhook in live mode. Razorpay charges its transaction fee on live payments only.

## Database
- `orders` is readable by admins (RLS `is_admin()`) and written only by the Worker.
- `mark_order_paid()` can be run only with the server key.

## Status (17 Dec 2026)
- **Live keys saved** as Cloudflare Worker secrets (`RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`). The live site reports payments mode `live`.
- A live ₹499 Razorpay order was created for a private test draft (no charge), and the payment window opens on a phone.
- `RAZORPAY_WEBHOOK_SECRET` is set (the endpoint answers 401 to an unsigned request). A payment is also looked up every 15 minutes, and a second payment for an invitation that is already paid is not captured.
- Fixed: the Publish dialog now closes before Razorpay opens. A modal `<dialog>` sits in the browser's top layer and covered the payment window.

## Tests (11 Dec 2026)
- **Logic, Razorpay simulated:** 13 checks passed:
  - forged signature rejected;
  - wrong amount rejected;
  - authorised → captured;
  - test mode never publishes;
  - repeat and webhook do not double-count;
  - paid or demo invitations cannot be charged.
- **Publish dialog:** checked at 390 px with payments off and in test mode. The real Razorpay script loads under the CSP.
- **Still to do:** a real test payment end to end once the keys are in Cloudflare.
