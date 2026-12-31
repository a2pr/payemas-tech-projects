# Event sites for studios (product 7)

Notion: https://app.notion.com/p/446d92dfb62981e3a1adcbe580d9150b
Rank: 21 in `docs/PRIORITY.md`, after the window. Starts when a studio asks for one, or earlier if the buffer allows. Estimate: about 8 h for the template, then about 3 h per event.
Status: not started. Draft 2026-12-30, decisions open (see Open questions).

Dance and pilates studios run special events (festivals, shows, workshops, end-of-year recitals, raffles) and need a page to share the details and sell tickets. wedance.live already did this for its 2026 raffle (`https://wedance.live/archived/2026/lottery/sales`). This project turns that page into a reusable event template and adds it to the consultancy offer as product 7.

## Goal
- One template that gives a studio an event page in about 3 h: event info, schedule, ticket sales by Pix, receipt by WhatsApp.
- No ticket fee for the studio (Sympla-style platforms take a cut of each ticket). That's the selling point.
- Out of scope: automatic payment confirmation, seat maps, check-in app, refunds. Those need a payment provider and come only if a client needs them.

## What wedance already has (repo `~/Documents/Personal/wedance`)
| Piece | wedance file | Reuse |
|---|---|---|
| Ticket picker and price calculation | `components/LotteryTicketPicker.vue`, `constants/lotteryTickets.ts` | Generalise to ticket types (e.g. inteira, meia, lote 1/2) |
| Pix QR + copia e cola | `components/LotteryPaymentSection.vue`, `constants/pix.ts` (code from `VITE_PIX_COPY_PASTE_CODE`) | As is, the studio's Pix key |
| Receipt by WhatsApp (prefilled message with tickets, total, seller) | `constants/lotteryComprovante.ts`, `constants/whatsapp.ts` | As is |
| Seller attribution (`?seller=` links) | `components/LotterySellerPicker.vue`, `constants/lotteryQueryParams.ts` | Optional: students selling to family and friends |
| Schedule | `views/EventsScheduleView.vue`, `views/DayView.vue` | Event programme |
| Registration form (aula avulsa) | `components/RegistrationForm.vue` | Workshops with sign-up |
| Analytics events | `utils/analytics.ts` | Sales funnel numbers for the client report |
| Archive after the event | `/archived/2026/...` routes, `ArchiveBanner.vue` | Page stays up as proof, marked as past |

## How it connects
```mermaid
flowchart LR
    W["wedance repo (raffle, schedule, form)"] -->|extract| T["Event template repo"]
    T -->|"config per event"| E["Client event page"]
    E -->|"Pix to the studio"| S["Studio"]
    E -->|"receipt + order by WhatsApp"| S
    E --> H["Hosting (product 3, static on Firebase)"]
    O["Consultancy offer (one-page offer, templates, catalogue)"] -->|"product 7"| E
    C["Company site (rank 6)"] -.->|"lists product 7 later"| O
```
- Money goes from the buyer straight to the studio by Pix. We never handle ticket money.
- The studio confirms each order by matching the WhatsApp receipt to its Pix statement. That's manual, fine up to a few hundred tickets.
- Personal data (buyer names, phones) arrives in the studio's WhatsApp. The studio is the controlador, we are the operador. The page carries the privacy notice from product 1.
- Event config is one file per event (name, date, venue, ticket types and prices, Pix code, WhatsApp number, schedule), so a new event is data, not code.

## Phases

### Phase 0: decisions (Human, 0.5 h)
| Task | Owner | Why |
|---|---|---|
| Answer the open questions below (price, scope, when to build) | Human | Business decisions. |

### Phase 1: template (AI, about 6 h; when a studio asks, or from the buffer)
| Task | Owner | Why |
|---|---|---|
| New repo from wedance (Vue 3 + Vite, Firebase Hosting), keep only the event pieces above | AI | wedance is proven in prod (PageSpeed Insights mobile 96/100/100/100, 2026-12-31). |
| One config file per event: info, ticket types, prices, Pix code, WhatsApp number, schedule, sales open/closed date | AI | New event = new config, no code changes. |
| Ticket types (inteira/meia/lotes) instead of the raffle's ticket bundles | AI | The one real generalisation. |
| Sales close automatically after the date; page switches to "evento encerrado" and later the archive banner | AI | The studio doesn't have to ask us to take it down. |
| Vitest checks for the price calculation and the WhatsApp message | AI | Money path: one check that fails if totals drift. |
| Privacy notice + cookie line (product 1 template) | AI | LGPD, buyer data. |

### Phase 2: sell it (about 1.5 h)
| Task | Owner | Why |
|---|---|---|
| Add product 7 to `consultancy-agency.md`, the one-page offer, the call script and the WhatsApp catalogue | AI drafts, Human approves | So leads see it. |
| Use the wedance raffle page as the demo | Human | It's live and real; no made-up demo needed. |
| Ask the studios in the tracker about upcoming events during the call | Human | Events have dates, so they create urgency. |

### Phase 3: first event (about 3 h per event)
| Task | Owner | Why |
|---|---|---|
| Fill the config, deploy, test a real Pix of R$1 | AI builds, Human tests the Pix | The payment path needs a real phone. |
| After the event: archive, send the sales numbers (visits, orders started, receipts sent) | AI | Case study and upsell to product 1. |

## Open questions for Andres
1. **Price:** a fixed price per event (suggested R$600 to R$900, hosting during sales included), or bundled into the care plan (one event page a year for care plan clients)?
2. **Scope at launch:** tickets + Pix + WhatsApp receipt + schedule only, with sign-up forms and seller links as extras?
3. **When to build:** wait for the first studio that asks (the wedance page is the demo), or build the template from the buffer before?
4. **Repo:** a new repo (`a2pr/event-template`), or a folder of configs inside one shared repo that deploys each event to its own Firebase site?
5. **Payment confirmation:** manual (receipt by WhatsApp, as wedance) is enough at launch? Automatic confirmation needs a provider such as Mercado Pago and a fee per ticket.
