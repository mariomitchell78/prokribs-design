# ProKribs product requirements (design V2)

Requirements implied by the V2 design. Each module lists what the product must do and the priority used in the inventory. Open policy questions are in PRODUCT_DECISIONS.md and are not settled here.

## Roles

| Role | Who | Sees |
| --- | --- | --- |
| Athlete | Verified pro athlete booking a 31+ night stay | Own bookings, payments, documents, messages |
| Host | Verified owner or authorized manager | Own properties, reservations, tenants, earnings |
| Team housing coordinator | Team staff who manage housing: coordinator, approver, owner or viewer | Only athletes and housing records they are authorized to manage |
| Administrator | ProKribs staff with full admin access | All queues, records, money actions and role management |
| Restricted administrator | ProKribs staff with a limited admin role | Assigned queues only; no money, suspension or verification decisions (see AdminRestricted) |

## Requirements by module

### Public, sign in, registration and verification (P0)
- R1 Sign up with role choice, phone and email verification, terms acceptance with versions recorded.
- R2 Identity check with ID and selfie; athletes add playing status proof; hosts add ownership proof.
- R3 Manual review with request-for-more-info, rejection with reason and appeal.
- R4 Sign in with password, Face ID and two step codes; lockout after repeated failures; account recovery with identity check.

### Discovery (P0 to P2)
- R5 Search by city or facility with commute times to practice facility, arena and airport.
- R6 Photos locked until the athlete is verified; exact address hidden until the booking is confirmed.
- R7 Listing detail with amenities, house rules, availability calendar, host profile and neighborhood.
- R8 Save homes, compare two or three, saved searches with alerts, recently viewed, private share links that expire, report a listing.

### Booking lifecycle (P0)
- R9 Pick dates of at least 31 nights; see the full cost breakdown before requesting.
- R10 Card held, not charged, until the host accepts; first payment is the first period plus fee plus deposit.
- R11 States: requested, accepted, payment required, confirmed, active, completed, declined, expired, cancelled, disputed.
- R12 Cancel with a reason and refund estimate (policy pending); change dates; extend stay with amendment.

### Athlete financial center (P0 to P1)
- R13 Overview of paid, upcoming and total; transaction list with search and filters; transaction, invoice and receipt detail.
- R14 Payment methods, autopay control with confirmation, failed payment recovery, refund request and status.
- R15 Numbers identical across athlete, host, team and admin views.

### Leases and documents (P0 to P1)
- R16 Stay agreement overview, readable review, simulated e-signature, signed confirmation, pending signature state.
- R17 Amendments for extensions and changes; document center with draft, pending, signed and expired states; uploads with expiry reminders.
- R18 Final legal text comes from counsel; prototype content is sample only.

### Living there and maintenance (P0 to P1)
- R19 Check-in details unlock before move-in; move-in and move-out photo checklists; deposit return.
- R20 Maintenance request by category with description, photos and urgency; timeline, appointment, host inbox, provider assignment, resolution confirmation, reopen, history.
- R21 Emergencies direct the athlete to call 911 first. No guaranteed response times are shown.

### Relocation (P0 to P3)
- R22 Trade or release flow: reason, destination city, move date, recommended homes, current agreement review, team and host approval, move-out and move-in coordination, completion.
- R23 Early exit terms are pending and shown as such.
- R24 Relocation services (furnishing, moving, utilities, internet, local services, concierge) are future concepts only.

### Host property management (P0 to P2)
- R25 Portfolio and per-property dashboards, listing status, availability calendar with blocked dates, pricing.
- R26 Reservations, booking finance from the host side, current tenants, upcoming departures.
- R27 Listing approval states, corrections, photo manager, listing preview.
- R28 Earnings, payout detail and history, payout failure recovery, reviews and responses.

### Team housing portal (P0 to P2)
- R29 Dashboard with arrivals, departures, pending approvals and relocation alerts.
- R30 Roster, athlete detail, invites, removal, history; search and recommend homes; assign and book on behalf with athlete approval.
- R31 Budget, allocation, expenses, billing and invoices, payment approval, reports and exports.
- R32 Staff invites, roles and permissions; activity log. Coordinators only see authorized athletes and never private payments or messages unless the team pays.

### Administration (P0 to P1)
- R33 User directory with athlete, host and team views; masked contact details revealed only with a logged reason.
- R34 Verification, property, appeal, dispute, damage claim and support queues.
- R35 Suspension and reinstatement with confirmation and second approver; refund approval with confirmation.
- R36 Booking and transaction detail using the same finance numbers; admin directory, invites, roles, restricted admin view, security alerts, audit log.

### Notifications and support (P0 to P2)
- R37 Inbox across hosts, support and team; notification center with categories; channel preferences with security and payments always on.
- R38 Support requests tied to bookings, ticket history, ticket detail, escalation.
- R39 Messaging model (direct or mediated) is a pending decision; both fit the same screens.

### Privacy, trust and account (P0 to P2)
- R40 Report and block users; verification and suspension appeals; restricted accounts with the exact fix.
- R41 Privacy preferences, identity documents list, retention information (pending), data requests, data download, deletion confirmation, security activity.

### App states (P0 to P1)
- R42 Shared patterns for loading, empty, no results, processing, success, rejected, expired, restricted, no access, confirmation, retry, error, offline, session expired and maintenance mode.

### Protection (P3, proposed)
- R43 Protection concepts only. No insurer, coverage limits, guarantees or policy language.

## Non-functional

- N1 Light and dark themes for every screen.
- N2 WCAG AA contrast; status never shown by color alone; 44 px touch targets.
- N3 No real identity documents, bank details or card numbers in the prototype.
- N4 Payments through Stripe in production; Stripe is the system of record for charges and payouts.
