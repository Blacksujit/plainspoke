# 051: ProgrammerNeeds badge in the footer

**Why**: Plainspoke is listed on ProgrammerNeeds. Its badge on our pages links visitors to the listing.
**Goal**: the badge sits in the footer of every page that has one, without changing the footer's spacing or look.

## Requirements
- FR-001 The badge is ProgrammerNeeds' own snippet: a link to the listing (with its utm tags) around the 220×54 badge
  image, opened in a new tab with `rel="noopener"`.
- FR-002 Wide screens (`desk`, 1200px and up): the badge sits after Terms, Privacy, Cancellation and Contact, on the
  same line, 24px after Contact, centred on it. Narrow screens: it gets its own row under the links, 16px down, the
  footer's own gap.
- FR-003 The image keeps its width and height attributes, so the footer does not jump when it loads.
- FR-004 The report-only CSP allows the image from `https://programmerneeds.com` and nothing wider.
- FR-005 The privacy page says the footer badge is loaded from ProgrammerNeeds.
- FR-006 (2026-12-31) The header also shows the badge, at 36px high, first in the header links (before Pricing, or
  before Home once signed in) at the links' own gap, from `md` (768px) up.
  Phones have no room beside the header links, so there it stays in the footer only.

## Design
`ProgrammerNeedsBadge.tsx` owns the snippet; `OfferHeader.tsx` and `OfferFooter.tsx` place it. The links and the badge share one wrapper, which is a column on narrow screens and a
row on `desk`, so the copyright line keeps the left side. The badge URL and image live in one `BADGE` constant there.
A plain `<img>` is used on purpose: the badge is drawn by ProgrammerNeeds, so `next/image` would only proxy it.
- FR-007 (2026-12-31) Below `md`, a slim strip under the 60px header row shows the badge at 32px high, left-aligned
  on the page column, 12px above the page.
