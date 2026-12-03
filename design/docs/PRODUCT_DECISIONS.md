# ProKribs product decisions

This file separates what the V2 design assumes from what still needs a decision. Anything marked "Decision pending" in a screen is listed here. Nothing in this file is a final business, legal or insurance policy.

## Assumptions used in the design (confirm or change)

| # | Assumption | Where it shows | Source |
| --- | --- | --- | --- |
| A1 | Stays are 31 nights or longer | Dates, Listing, search filters | ProKribs product brief |
| A2 | Guest service fee is 10% of rent, charged with each period | Checkout, BeforeRequest, Transactions, all finance screens | Internal PRD |
| A3 | Host fee is 10% of rent, deducted from each payout | HostBookingFinance, PayoutDetail, AdminBookingDetail | Internal PRD |
| A4 | Security deposit is $500 and refundable | Checkout, DepositReturn, AdminTransactionDetail | Internal PRD default |
| A5 | First payment is the first period's rent plus fee plus deposit, never the whole stay | Checkout, PaymentRequired, BookingConfirmed | V2 brief |
| A6 | Later periods are charged on the 1st with autopay on by default | UpcomingPayments, Autopay | Design assumption |
| A7 | Card is held, not charged, until the host accepts | Checkout, Requested | Design assumption based on Stripe authorizations |
| A8 | Host contact details and exact address stay hidden until a booking is confirmed | Inbox, Listing, CommuteDetails, HostProfile | Security brief |
| A9 | Two strike house rules policy | HouseRules, StrikeNotice, AccountSuspended | Existing V1 design |
| A10 | Team coordinators only see athletes they manage and only housing status, not private payments or messages | Team portal, TeamPermissions | V2 brief |
| A11 | A restricted admin role exists and cannot touch money, suspensions or verification decisions | AdminRestricted, AdminRoles | Design assumption |
| A12 | Suspensions and large refunds need a second admin | AdminSuspend, AdminRefundApproval | Design assumption |
| A13 | Selfies are deleted after the identity check | RecoveryVerify, DataRetention | Design assumption |

## Decisions pending

| # | Decision | Related screens | Why it matters |
| --- | --- | --- | --- |
| D1 | Cancellation policy and refund rules | Checkout, CancelBooking, RefundEstimate | Drives refund math and legal text |
| D2 | Early exit when traded or released: notice period, remaining rent, fees | EarlyExit, RelocEmergency, RelocLeaseReview | Core promise to athletes; needs counsel and host buy-in |
| D3 | Final partial month pricing | ExtendStay, UpcomingPayments | Prototype shows daily rate = monthly x 12 / 365 as an example only |
| D4 | Lodging tax per state | Checkout, invoices | Prototype shows $0 under a 31+ night exemption, to be confirmed per state |
| D5 | Late payment policy | PaymentFailed, UpcomingPayments | Grace period, fees, impact on standing |
| D6 | Deposit return timing and claim window | Payments, DepositReturn, FAQ | Must match state law |
| D7 | Host response window for requests | Requested, RelocationStatus | Prototype uses 24 hours only as an example |
| D8 | Verification and appeal review times | UnderReview, MoreInfoNeeded, VerificationAppeal, Escalation | Do not promise times until staffing is known |
| D9 | Support hours and contact details | Support, Contact | Removed the V1 "24/7" and "under 2 minutes" claims |
| D10 | Messaging model: direct with hidden contact info, or mediated by a concierge | MessagingPolicy | Both fit the same Inbox screens |
| D11 | Data retention periods per data type | DataRetention, DocumentDetail, DeletionConfirmed | Needs privacy counsel |
| D12 | Team billing and pilot terms | TeamBilling, AdminTeams | Consolidated invoicing, payment terms |
| D13 | Final legal agreements (Terms, Privacy, stay agreement template) | LegalDoc, LeaseReview | Prototype uses draft layout and sample clauses only |
| D14 | Maintenance responsibilities and response expectations | MaintUrgency, HostMaintInbox | No guaranteed response times are shown |

## Proposed features (Future scope, not committed)

| Feature | Screens | Status |
| --- | --- | --- |
| Protection products (renters insurance, damage protection, deposit alternative, trade and release protection, host protection, host liability) | ProtectionOverview and 8 related screens | No insurer, limits or terms chosen. Pending commercial and legal approval |
| Relocation services (furnishing, moving, utilities, internet, local services, concierge) | RelocServices and 6 related screens | No partners chosen |

## Design decisions made in V2

- Light and dark are themes of one screen, never counted twice.
- Every money value comes from one demo finance model so athlete, host, team and admin screens agree.
- Property photos are CSS illustrations in the prototype. Real photography is needed before launch.
- The mobile admin app covers urgent work. A desktop admin portal is still recommended.
- The V2 source of truth is the repo (design/src). The Claude canvas holds V1 and was not expanded because of its file limit.
