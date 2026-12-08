# ProKribs design inventory

Generated from design/src by design/tools/gen_docs.py. Do not edit by hand; rebuild instead.

## Counts

- Unique functional screens: 306 (light and dark are two themes of one screen and are counted once)
- Original V1 screens: 78
- New in V2: 228
- V1 screens improved in V2: 27
- Modules: 18
- End to end journeys: 9
- Scope: Core 287, Future 16, Prototype 2, Decision 1
- Priority: P0 134, P1 134, P2 22, P3 16

Priority key: P0 needed for launch, P1 soon after launch, P2 nice to have, P3 future concept.

Scope key: Core is planned product, Future is a proposed feature pending commercial and legal approval, Decision is a screen that exists to help the team make a pending decision, Prototype is a demo tool only.

## Modules

| Module | Key | Screens | New |
| --- | --- | --- | --- |
| Public and sign in | auth | 10 | 0 |
| Registration and verification | onboard | 6 | 0 |
| Property discovery | discover | 19 | 13 |
| Booking management | booking | 20 | 15 |
| Athlete financial center | finance | 20 | 13 |
| Leases and documents | lease | 13 | 13 |
| Living there | stay | 5 | 0 |
| Maintenance | maint | 17 | 15 |
| Relocation | reloc | 22 | 20 |
| Host property management | host | 28 | 23 |
| Team housing portal | team | 40 | 38 |
| Administration | admin | 36 | 30 |
| Notifications and support | comms | 16 | 10 |
| Privacy, trust and account | trust | 27 | 18 |
| Protection (proposed) | protect | 9 | 9 |
| App states | states | 14 | 9 |
| Account and settings | settings | 2 | 0 |
| Prototype tools | demo | 2 | 2 |

## Public and sign in

### Terms and agreements (Agreements)

- Status: Original V1 (V1 ref 02b)
- Role: All roles
- Purpose: Accept terms, privacy and house rules during sign up.
- Entry points: Terms of Service (LegalDoc), Security and privacy (Security), Create account (SignUp)
- Actions and destinations: Create account (SignUp), Verify phone and email (VerifyPhone)
- Data: Agreement versions accepted
- States: Unchecked
- Permissions: Public
- Priority: P0
- Scope: Core

### Already registered (DuplicateAccount)

- Status: Original V1 (V1 ref 39)
- Role: All roles
- Purpose: Email or phone already registered.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Contact us (Contact), Sign in (SignIn), Create account (SignUp)
- Data: None
- States: Error
- Permissions: Public
- Priority: P1
- Scope: Core

### Email confirmed (EmailVerified)

- Status: Original V1 (V1 ref 37)
- Role: All roles
- Purpose: Email link confirmed.
- Entry points: Verify phone and email (VerifyPhone)
- Actions and destinations: ID and selfie (VerifyID)
- Data: None
- States: Success
- Permissions: Public
- Priority: P1
- Scope: Core

### Reset password (ForgotPassword)

- Status: Original V1 (V1 ref 30b)
- Role: All roles
- Purpose: Reset a password by email.
- Entry points: Signed in devices (Devices), Account secured (SecureAccount), Security and privacy (Security), Sign in (SignIn), Too many attempts (SignInLocked)
- Actions and destinations: Sign in (SignIn)
- Data: Email
- States: Sent
- Permissions: Public
- Priority: P0
- Scope: Core

### Welcome (Main)

- Status: Improved in V2 (V1 ref 01)
- Role: All roles
- Purpose: Welcome and entry to sign up or sign in.
- Entry points: Deletion confirmation (DeletionConfirmed), Expired state (ExpiredState), Pick up where you left off (ResumeSignup), Security and privacy (Security), Sign in (SignIn), Create account (SignUp), Team staff invite (TeamInvite)
- Actions and destinations: Sign in (SignIn), Create account (SignUp)
- Data: None
- States: First launch
- Permissions: Public
- Priority: P0
- Scope: Core
- V2 changes: Illustration replaces hero photo placeholder

### Sign in (SignIn)

- Status: Original V1 (V1 ref 30)
- Role: All roles
- Purpose: Sign in with password or Face ID.
- Entry points: Account recovery (AccountRecovery), Already registered (DuplicateAccount), Expired state (ExpiredState), Reset password (ForgotPassword), Welcome (Main), Session timed out (SessionExpired), Too many attempts (SignInLocked), Two step code (TwoStep)
- Actions and destinations: Reset password (ForgotPassword), Home (Home), Welcome (Main), Create account (SignUp), Two step code (TwoStep)
- Data: Credentials
- States: Errors
- Permissions: Public
- Priority: P0
- Scope: Core

### Too many attempts (SignInLocked)

- Status: Original V1 (V1 ref 31)
- Role: All roles
- Purpose: Too many attempts lockout.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Contact us (Contact), Reset password (ForgotPassword), Sign in (SignIn)
- Data: None
- States: Locked
- Permissions: Public
- Priority: P1
- Scope: Core

### Create account (SignUp)

- Status: Original V1 (V1 ref 02)
- Role: All roles
- Purpose: Create an account and pick a role.
- Entry points: Terms and agreements (Agreements), Already registered (DuplicateAccount), Host agreements (HostAgreements), Welcome (Main), Sign in (SignIn), Team staff invite (TeamInvite), Verify phone and email (VerifyPhone)
- Actions and destinations: Terms and agreements (Agreements), Welcome (Main)
- Data: Name, email, phone, role
- States: Validation errors, duplicate
- Permissions: Public
- Priority: P0
- Scope: Core

### Two step code (TwoStep)

- Status: Original V1 (V1 ref 32)
- Role: All roles
- Purpose: Two step code at sign in.
- Entry points: Sign in (SignIn)
- Actions and destinations: Home (Home), Sign in (SignIn)
- Data: Code
- States: Wrong code
- Permissions: Signing in user
- Priority: P0
- Scope: Core

### Verify phone and email (VerifyPhone)

- Status: Original V1 (V1 ref 03)
- Role: All roles
- Purpose: Confirm phone and email with codes.
- Entry points: Terms and agreements (Agreements), ID and selfie (VerifyID)
- Actions and destinations: Email confirmed (EmailVerified), Create account (SignUp), ID and selfie (VerifyID)
- Data: Codes
- States: Wrong code, resend
- Permissions: Signing up user
- Priority: P0
- Scope: Core


## Registration and verification

### Playing status (AthleteProfile)

- Status: Improved in V2 (V1 ref 05)
- Role: Athlete
- Purpose: Playing status, league and team.
- Entry points: ID and selfie (VerifyID)
- Actions and destinations: Under review (UnderReview), ID and selfie (VerifyID)
- Data: League, team, status proof
- States: None
- Permissions: Athlete
- Priority: P0
- Scope: Core
- V2 changes: Fictional league and team instead of placeholders

### More info needed (MoreInfoNeeded)

- Status: Improved in V2 (V1 ref 42)
- Role: Athlete, Host
- Purpose: Reviewer asked for another document.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Home (Home)
- Data: Request reason
- States: None
- Permissions: Applicant
- Priority: P0
- Scope: Core
- V2 changes: No invented review time

### Proof of ownership (OwnershipProof)

- Status: Original V1 (V1 ref 61)
- Role: Host
- Purpose: Upload proof of ownership.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Listing editor (ListingEditor)
- Data: Documents
- States: None
- Permissions: Host
- Priority: P0
- Scope: Core

### Pick up where you left off (ResumeSignup)

- Status: Original V1 (V1 ref 38)
- Role: All roles
- Purpose: Continue an unfinished sign up.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Welcome (Main), ID and selfie (VerifyID)
- Data: Sign up progress
- States: None
- Permissions: Applicant
- Priority: P1
- Scope: Core

### Under review (UnderReview)

- Status: Improved in V2 (V1 ref 06)
- Role: Athlete, Host
- Purpose: Account waiting on manual review.
- Entry points: Playing status (AthleteProfile), Notifications (Notifications), Photos locked until approved (PhotosLocked)
- Actions and destinations: Home (Home)
- Data: Review status
- States: Pending
- Permissions: Applicant
- Priority: P0
- Scope: Core
- V2 changes: No invented review time

### ID and selfie (VerifyID)

- Status: Improved in V2 (V1 ref 04)
- Role: Athlete, Host
- Purpose: ID photo and selfie for identity checks.
- Entry points: Playing status (AthleteProfile), Email confirmed (EmailVerified), Pick up where you left off (ResumeSignup), Verification rejected (VerificationRejected), Verify phone and email (VerifyPhone)
- Actions and destinations: Playing status (AthleteProfile), Verify phone and email (VerifyPhone)
- Data: ID and selfie (simulated)
- States: Retake, failed
- Permissions: Signing up user
- Priority: P0
- Scope: Core
- V2 changes: Camera frame instead of placeholder text


## Property discovery

### Filters (Filters)

- Status: Original V1 (V1 ref 43)
- Role: Athlete
- Purpose: Filter by price, rooms, amenities, commute.
- Entry points: No homes found (NoResults), Search and map (Search)
- Actions and destinations: Search and map (Search)
- Data: Filters
- States: None
- Permissions: Athlete
- Priority: P1
- Scope: Core

### Home (Home)

- Status: Improved in V2 (V1 ref 07)
- Role: Athlete
- Purpose: Athlete home: season, homes near facility.
- Entry points: Active stay (ActiveStay), Conversations (Conversations), Prototype role switcher (DemoHub), Document center (DocumentCenter), Empty state (EmptyState), Something went wrong (ErrorScreen), Financial overview (FinOverview), Invoice history (Invoices), Loading state (LoadingState), Maintenance dashboard (MaintDashboard), Maintenance request details (MaintDetail), Maintenance history (MaintHistory), More info needed (MoreInfoNeeded), My trips (MyTrips), New sign in alert (NewSignInAlert), No access (NoAccess), Notification center (NotificationCenter), No connection (Offline), Payment methods (PaymentMethods), Updated terms (PolicyUpdate), Privacy preferences (PrivacyPrefs), Account (Profile), Recently viewed (RecentlyViewed), Refund status (RefundStatus), Relocation dashboard (RelocationDashboard), Request declined (RequestDeclined), Request expired (RequestExpired), Saved searches (SavedSearches), Search and map (Search), Account secured (SecureAccount), Session timed out (SessionExpired), Sign in (SignIn), Signed agreements (SignedAgreements), Athlete approval (athlete view) (TeamAthleteApproval), Transaction history (Transactions), Trip (Trip), Two step code (TwoStep), Under review (UnderReview), Upcoming payments (UpcomingPayments)
- Actions and destinations: Conversations (Conversations), Listing detail (Listing), My trips (MyTrips), Notifications (Notifications), Account (Profile), Search and map (Search)
- Data: Season, listings
- States: Loading, empty
- Permissions: Athlete
- Priority: P0
- Scope: Core
- V2 changes: Illustrations replace photo placeholders; Tab bar now opens My trips and Inbox

### Listing detail (Listing)

- Status: Improved in V2 (V1 ref 09)
- Role: Athlete
- Purpose: Listing detail with commute, host and price.
- Entry points: Amenities (Amenities), Commute details (CommuteDetails), Completed stay (CompletedStay), Choose your stay (Dates), Extension rejection (ExtensionRejected), Home (Home), Host profile (HostProfile), Listing photos (unlocked) (ListingGallery), Listing rules (ListingRules), Neighborhood information (Neighborhood), Property availability (PropertyAvailability), Recently viewed (RecentlyViewed), Recommended housing (RelocRecommended), Report listing (ReportListing), Request declined (RequestDeclined), Saved homes (Saved), Saved search alert (SavedSearchAlert), Search and map (Search), Secure listing share (ShareListing)
- Actions and destinations: Amenities (Amenities), Commute details (CommuteDetails), Choose your stay (Dates), Host profile (HostProfile), Listing photos (unlocked) (ListingGallery), Listing rules (ListingRules), Neighborhood information (Neighborhood), Property availability (PropertyAvailability), Report listing (ReportListing), Search and map (Search), Secure listing share (ShareListing)
- Data: Listing
- States: Photos locked
- Permissions: Athlete
- Priority: P0
- Scope: Core
- V2 changes: Illustration replaces photo placeholder; opens the photo gallery; Host, commute and detail links open the new discovery screens

### Photos locked until approved (PhotosLocked)

- Status: Original V1 (V1 ref 45)
- Role: Athlete
- Purpose: Photos hidden until verified.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Search and map (Search), Under review (UnderReview)
- Data: None
- States: Locked
- Permissions: Unverified athlete
- Priority: P0
- Scope: Core

### Saved homes (Saved)

- Status: Improved in V2 (V1 ref 10b)
- Role: Athlete
- Purpose: Saved homes.
- Entry points: Property comparison (CompareListings), Notifications (Notifications), Account (Profile), Saved searches (SavedSearches)
- Actions and destinations: Listing detail (Listing), Account (Profile)
- Data: Saved listings
- States: Empty
- Permissions: Athlete
- Priority: P1
- Scope: Core
- V2 changes: Illustrated thumbnails replace empty photo boxes

### Search and map (Search)

- Status: Improved in V2 (V1 ref 08)
- Role: Athlete
- Purpose: Search with map and list.
- Entry points: Active stay (ActiveStay), Cancellation confirmation (CancelConfirmed), Conversations (Conversations), Document center (DocumentCenter), Early move-out confirmed (EarlyExitConfirm), Empty state (EmptyState), Extension rejection (ExtensionRejected), Filters (Filters), Financial overview (FinOverview), Home (Home), Invoice history (Invoices), Listing detail (Listing), Loading state (LoadingState), Maintenance dashboard (MaintDashboard), Maintenance request details (MaintDetail), Maintenance history (MaintHistory), My trips (MyTrips), No homes found (NoResults), Notification center (NotificationCenter), Payment methods (PaymentMethods), Photos locked until approved (PhotosLocked), Privacy preferences (PrivacyPrefs), Account (Profile), Recently viewed (RecentlyViewed), Refund status (RefundStatus), Relocation dashboard (RelocationDashboard), Request declined (RequestDeclined), Request expired (RequestExpired), Saved searches (SavedSearches), Signed agreements (SignedAgreements), Athlete approval (athlete view) (TeamAthleteApproval), Transaction history (Transactions), Trip (Trip), Upcoming payments (UpcomingPayments)
- Actions and destinations: Conversations (Conversations), Choose your stay (Dates), Filters (Filters), Home (Home), Listing detail (Listing), My trips (MyTrips), Account (Profile)
- Data: Listings
- States: No results
- Permissions: Athlete
- Priority: P0
- Scope: Core
- V2 changes: Illustrations replace photo and map placeholders; Tab bar now opens My trips and Inbox

### Listing rules (ListingRules)

- Status: New in V2
- Role: Athlete
- Purpose: Host rules for this home before requesting.
- Entry points: Before you request (policies) (BeforeRequest), Listing detail (Listing)
- Actions and destinations: House rules and strikes (HouseRules), Listing detail (Listing)
- Data: Listing rules
- States: None
- Permissions: Public listing data
- Priority: P0
- Scope: Core

### Amenities (Amenities)

- Status: New in V2
- Role: Athlete
- Purpose: Full amenity list grouped by what athletes care about.
- Entry points: Before you request (policies) (BeforeRequest), Listing detail (Listing)
- Actions and destinations: Listing detail (Listing)
- Data: Amenities
- States: None
- Permissions: Public
- Priority: P1
- Scope: Core

### Property comparison (CompareListings)

- Status: New in V2
- Role: Athlete
- Purpose: Side by side comparison of saved homes.
- Entry points: Recommended housing (RelocRecommended)
- Actions and destinations: Before you request (policies) (BeforeRequest), Saved homes (Saved)
- Data: 2 to 3 listings
- States: Fewer than 2 saved
- Permissions: Athlete
- Priority: P1
- Scope: Core

### Commute details (CommuteDetails)

- Status: New in V2
- Role: Athlete
- Purpose: Drive times to facility, arena and airport.
- Entry points: Listing detail (Listing)
- Actions and destinations: Listing detail (Listing)
- Data: Facility locations, route times
- States: Location approximate
- Permissions: Public; exact address after booking
- Priority: P1
- Scope: Core

### Neighborhood information (Neighborhood)

- Status: New in V2
- Role: Athlete
- Purpose: What the area is like.
- Entry points: Listing detail (Listing)
- Actions and destinations: Listing detail (Listing)
- Data: Neighborhood content
- States: None
- Permissions: Public
- Priority: P2
- Scope: Core

### Property availability (PropertyAvailability)

- Status: New in V2
- Role: Athlete
- Purpose: Open and booked dates before picking a stay.
- Entry points: Listing detail (Listing)
- Actions and destinations: Choose your stay (Dates), Listing detail (Listing)
- Data: Availability
- States: None
- Permissions: Public
- Priority: P1
- Scope: Core

### Host profile (HostProfile)

- Status: New in V2
- Role: Athlete
- Purpose: Who the host is, with verification and track record.
- Entry points: Listing detail (Listing)
- Actions and destinations: Listing detail (Listing)
- Data: Host public profile
- States: None
- Permissions: Public profile fields only
- Priority: P1
- Scope: Core

### Secure listing share (ShareListing)

- Status: New in V2
- Role: Athlete
- Purpose: Share a listing privately with an expiring link.
- Entry points: Listing detail (Listing)
- Actions and destinations: Listing detail (Listing)
- Data: Share link settings
- States: Expired link
- Permissions: Signed in users
- Priority: P2
- Scope: Core

### Report listing (ReportListing)

- Status: New in V2
- Role: Athlete
- Purpose: Flag a listing that seems wrong or unsafe.
- Entry points: Listing detail (Listing)
- Actions and destinations: Listing detail (Listing)
- Data: Report
- States: None
- Permissions: Signed in
- Priority: P1
- Scope: Core

### Recently viewed (RecentlyViewed)

- Status: New in V2
- Role: Athlete
- Purpose: Homes looked at recently.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Conversations (Conversations), Home (Home), Listing detail (Listing), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: View history (on device)
- States: Empty
- Permissions: Own account
- Priority: P2
- Scope: Core

### Saved searches (SavedSearches)

- Status: New in V2
- Role: Athlete
- Purpose: Searches saved with alerts on or off.
- Entry points: Saved search alert (SavedSearchAlert)
- Actions and destinations: Conversations (Conversations), Home (Home), My trips (MyTrips), Account (Profile), Saved homes (Saved), Saved search alert (SavedSearchAlert), Search and map (Search)
- Data: Saved searches
- States: Empty
- Permissions: Own account
- Priority: P2
- Scope: Core

### Saved search alert (SavedSearchAlert)

- Status: New in V2
- Role: Athlete
- Purpose: Homes that newly match a saved search.
- Entry points: Saved searches (SavedSearches)
- Actions and destinations: Listing detail (Listing), Saved searches (SavedSearches)
- Data: Matches
- States: None
- Permissions: Own account
- Priority: P2
- Scope: Core

### Listing photos (unlocked) (ListingGallery)

- Status: New in V2
- Role: Athlete
- Purpose: Full photo set once verified; locked state is Photos locked.
- Entry points: Listing detail (Listing)
- Actions and destinations: Listing detail (Listing)
- Data: Listing photos
- States: Locked (PhotosLocked), loading
- Permissions: Verified athletes
- Priority: P1
- Scope: Core


## Booking management

### Review and pay (Checkout)

- Status: Improved in V2 (V1 ref 11)
- Role: Athlete
- Purpose: Review costs and request to book.
- Entry points: Add a card (AddCard), Before you request (policies) (BeforeRequest), Choose your stay (Dates), Request expired (RequestExpired)
- Actions and destinations: Add a card (AddCard), Choose your stay (Dates), Request sent (Requested)
- Data: Booking finance (central model)
- States: Card error
- Permissions: Verified athlete
- Priority: P0
- Scope: Core
- V2 changes: Pending pill for cancellation policy; taxes line added to match the central finance model; Illustrated thumbnails replace empty photo boxes

### Choose your stay (Dates)

- Status: Original V1 (V1 ref 10)
- Role: Athlete
- Purpose: Choose a 31+ night stay.
- Entry points: Before you request (policies) (BeforeRequest), Review and pay (Checkout), Listing detail (Listing), Property availability (PropertyAvailability), Search and map (Search)
- Actions and destinations: Review and pay (Checkout), Listing detail (Listing)
- Data: Dates
- States: Under 31 nights
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Request declined (RequestDeclined)

- Status: Original V1 (V1 ref 48)
- Role: Athlete
- Purpose: Host declined the request.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Home (Home), Listing detail (Listing), Search and map (Search)
- Data: None
- States: Declined
- Permissions: Athlete
- Priority: P1
- Scope: Core

### Request expired (RequestExpired)

- Status: Original V1 (V1 ref 49)
- Role: Athlete
- Purpose: Host didn't respond in time.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Review and pay (Checkout), Home (Home), Search and map (Search)
- Data: None
- States: Expired
- Permissions: Athlete
- Priority: P1
- Scope: Core

### Request sent (Requested)

- Status: Original V1 (V1 ref 12)
- Role: Athlete
- Purpose: Request sent, waiting on host.
- Entry points: Review and pay (Checkout), My trips (MyTrips), Notifications (Notifications), Turn on notifications (PushPermission)
- Actions and destinations: Messages (Inbox), Trip (Trip)
- Data: Request
- States: Pending
- Permissions: Athlete
- Priority: P0
- Scope: Core

### My trips (MyTrips)

- Status: New in V2
- Role: Athlete
- Purpose: All requests and stays grouped as upcoming, active and past.
- Entry points: Active stay (ActiveStay), Accepted booking (BookingAccepted), Cancellation confirmation (CancelConfirmed), Completed stay (CompletedStay), Conversations (Conversations), Prototype role switcher (DemoHub), Disputed booking (DisputedBooking), Document center (DocumentCenter), Empty state (EmptyState), Financial overview (FinOverview), Home (Home), Invoice history (Invoices), Loading state (LoadingState), Maintenance dashboard (MaintDashboard), Maintenance request details (MaintDetail), Maintenance history (MaintHistory), Notification center (NotificationCenter), Payment methods (PaymentMethods), Payment required (PaymentRequired), Privacy preferences (PrivacyPrefs), Account (Profile), Recently viewed (RecentlyViewed), Refund status (RefundStatus), Upcoming relocation (RelocUpcoming), Relocation dashboard (RelocationDashboard), Booking request details (RequestDetails), Saved searches (SavedSearches), Search and map (Search), Signed agreements (SignedAgreements), Transaction history (Transactions), Trip (Trip), Upcoming payments (UpcomingPayments)
- Actions and destinations: Active stay (ActiveStay), Cancellation confirmation (CancelConfirmed), Completed stay (CompletedStay), Conversations (Conversations), Home (Home), Payment required (PaymentRequired), Account (Profile), Request sent (Requested), Search and map (Search), Trip (Trip)
- Data: Bookings with status and dates
- States: Empty per tab, loading, error
- Permissions: Own bookings
- Priority: P0
- Scope: Core

### Before you request (policies) (BeforeRequest)

- Status: New in V2
- Role: Athlete
- Purpose: Shows capacity, pets, rules, amenities, cancellation terms and every fee before committing.
- Entry points: Property comparison (CompareListings)
- Actions and destinations: Amenities (Amenities), Review and pay (Checkout), Choose your stay (Dates), Listing rules (ListingRules)
- Data: Listing policies, price quote
- States: Quote loading, quote error
- Permissions: Verified athlete to continue
- Priority: P0
- Scope: Core

### Booking request details (RequestDetails)

- Status: New in V2
- Role: Athlete
- Purpose: Full detail of a sent request with timeline and the next step.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Cancel booking (CancelBooking), Messages (Inbox), My trips (MyTrips)
- Data: Booking request, hold amount, countdown
- States: Pending, expired, declined
- Permissions: Requesting athlete
- Priority: P0
- Scope: Core

### Accepted booking (BookingAccepted)

- Status: New in V2
- Role: Athlete
- Purpose: Moment the host accepts, with the signature as the next action.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Lease review (LeaseReview), My trips (MyTrips), Trip (Trip)
- Data: Booking, charge result
- States: Success; payment failed variant goes to Payment required
- Permissions: Requesting athlete
- Priority: P0
- Scope: Core

### Payment required (PaymentRequired)

- Status: New in V2
- Role: Athlete
- Purpose: Accepted booking waiting on payment, with deadline and amounts.
- Entry points: My trips (MyTrips), Notification center (NotificationCenter)
- Actions and destinations: My trips (MyTrips), Payment confirmation (PaymentConfirmation), Payment methods (PaymentMethods)
- Data: Booking, amount due today, deadline
- States: Overdue, paid
- Permissions: Requesting athlete
- Priority: P0
- Scope: Core

### Booking confirmed (BookingConfirmed)

- Status: New in V2
- Role: Athlete
- Purpose: Success screen after payment with key dates.
- Entry points: Athlete approval (athlete view) (TeamAthleteApproval), Transaction details (TransactionDetail)
- Actions and destinations: Lease review (LeaseReview), Trip (Trip)
- Data: Booking summary
- States: Success
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Active stay (ActiveStay)

- Status: New in V2
- Role: Athlete
- Purpose: Hub during the stay: rent, rules standing, maintenance and changes.
- Entry points: Extend stay (ExtendStay), Extension rejection (ExtensionRejected), Invoice details (InvoiceDetail), Lease agreement overview (LeaseOverview), Maintenance dashboard (MaintDashboard), Request submitted (MaintSubmitted), My trips (MyTrips), Relocation completed (RelocCompleted)
- Actions and destinations: Check-in details unlocked (CheckInDetails), Conversations (Conversations), Extend stay (ExtendStay), Home (Home), House rules and strikes (HouseRules), Lease agreement overview (LeaseOverview), Maintenance dashboard (MaintDashboard), My trips (MyTrips), Account (Profile), Relocation dashboard (RelocationDashboard), Search and map (Search), Upcoming payments (UpcomingPayments)
- Data: Active booking, next charge, strikes, open requests
- States: Loading
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Completed stay (CompletedStay)

- Status: New in V2
- Role: Athlete
- Purpose: Wrap-up of a finished stay: money, deposit, review.
- Entry points: My trips (MyTrips)
- Actions and destinations: Invoice history (Invoices), Listing detail (Listing), My trips (MyTrips), Review your stay (Review)
- Data: Completed booking, totals
- States: None
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Cancel booking (CancelBooking)

- Status: New in V2
- Role: Athlete
- Purpose: Start a cancellation and route trades or releases to relocation.
- Entry points: Cancellation reason (CancelReason), Booking request details (RequestDetails)
- Actions and destinations: Cancellation reason (CancelReason), Refund estimate (RefundEstimate), Relocation dashboard (RelocationDashboard), Trip (Trip)
- Data: Booking, policy reference
- States: Not cancellable (active stay) variant
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Cancellation reason (CancelReason)

- Status: New in V2
- Role: Athlete
- Purpose: Capture why the stay is being cancelled.
- Entry points: Cancel booking (CancelBooking), Refund estimate (RefundEstimate)
- Actions and destinations: Cancel booking (CancelBooking), Refund estimate (RefundEstimate)
- Data: Reason codes
- States: Validation
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Refund estimate (RefundEstimate)

- Status: New in V2
- Role: Athlete
- Purpose: Show what money comes back before confirming.
- Entry points: Cancel booking (CancelBooking), Cancellation reason (CancelReason)
- Actions and destinations: Cancellation confirmation (CancelConfirmed), Cancellation reason (CancelReason), Trip (Trip)
- Data: Payments to date, policy outcome
- States: Confirmation required
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Cancellation confirmation (CancelConfirmed)

- Status: New in V2
- Role: Athlete
- Purpose: Clear end state after cancelling.
- Entry points: My trips (MyTrips), Refund estimate (RefundEstimate)
- Actions and destinations: My trips (MyTrips), Search and map (Search)
- Data: Cancellation record
- States: Success
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Change booking dates (ChangeDates)

- Status: New in V2
- Role: Athlete
- Purpose: Request different dates on a confirmed booking.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Extension approval (ExtensionApproved), Trip (Trip)
- Data: Availability, current dates
- States: Unavailable dates, pending approval
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Extend stay (ExtendStay)

- Status: New in V2
- Role: Athlete
- Purpose: Request a longer stay, also used for playoff runs; creates a lease extension request.
- Entry points: Active stay (ActiveStay), Upcoming relocation (RelocUpcoming)
- Actions and destinations: Active stay (ActiveStay), Extension approval (ExtensionApproved)
- Data: Availability after move-out, price for added nights
- States: Not available, pending, approved, declined
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Disputed booking (DisputedBooking)

- Status: New in V2
- Role: Athlete
- Purpose: Follow a disputed booking to a decision.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Document upload (DocumentUpload), Move-out checklist (MoveOut), My trips (MyTrips), New support request (SupportNew)
- Data: Dispute record, evidence
- States: Open, decided
- Permissions: Parties to the booking
- Priority: P1
- Scope: Core


## Athlete financial center

### Add a card (AddCard)

- Status: Original V1 (V1 ref 47)
- Role: Athlete
- Purpose: Add a card through Stripe (simulated).
- Entry points: Review and pay (Checkout), Payment didn't go through (PaymentFailed), Payment methods (PaymentMethods), Payment schedule (Payments), Rent reminder (RentReminder)
- Actions and destinations: Review and pay (Checkout)
- Data: Card (Stripe element)
- States: Declined
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Set up payouts (ConnectPayouts)

- Status: Original V1 (V1 ref 60)
- Role: Host
- Purpose: Set up payouts with Stripe Connect.
- Entry points: Host earnings overview (HostEarnings), Payout failure (PayoutFailure), Payouts (Payouts)
- Actions and destinations: Host today (HostHome), Payouts (Payouts)
- Data: Payout account (simulated)
- States: None
- Permissions: Host
- Priority: P0
- Scope: Core

### Deposit return (DepositReturn)

- Status: Improved in V2 (V1 ref 52)
- Role: Athlete
- Purpose: Deposit returned after move-out.
- Entry points: Financial overview (FinOverview)
- Actions and destinations: Payment schedule (Payments), Trip (Trip)
- Data: Deposit
- States: None
- Permissions: Booking athlete
- Priority: P1
- Scope: Core
- V2 changes: Removed unknown business-day count

### Payment didn't go through (PaymentFailed)

- Status: Original V1 (V1 ref 51)
- Role: Athlete
- Purpose: A payment didn't go through.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Add a card (AddCard), Help (Support), Trip (Trip)
- Data: Failed charge
- States: None
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Payment schedule (Payments)

- Status: Improved in V2 (V1 ref 14)
- Role: Athlete
- Purpose: Payment schedule for a stay.
- Entry points: Deposit return (DepositReturn), Financial overview (FinOverview), Account (Profile), Rent reminder (RentReminder), Help (Support), Trip (Trip)
- Actions and destinations: Add a card (AddCard), Financial overview (FinOverview), Trip (Trip)
- Data: Payment periods
- States: None
- Permissions: Booking athlete
- Priority: P0
- Scope: Core
- V2 changes: Pending pill for deposit timing; links to the new payment center; Payment center link

### Payouts (Payouts)

- Status: Improved in V2 (V1 ref 21)
- Role: Host
- Purpose: Payout list.
- Entry points: Set up payouts (ConnectPayouts), File a damage claim (DamageClaim), Host earnings overview (HostEarnings)
- Actions and destinations: Set up payouts (ConnectPayouts), Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Property portfolio (Portfolio), Account (Profile)
- Data: Payouts
- States: None
- Permissions: Host
- Priority: P1
- Scope: Core
- V2 changes: Host tab bar matches V2 (Properties, Inbox, Earnings, Profile)

### Rent reminder (RentReminder)

- Status: Original V1 (V1 ref 50)
- Role: Athlete
- Purpose: Upcoming rent reminder.
- Entry points: Upcoming payments (UpcomingPayments)
- Actions and destinations: Add a card (AddCard), Payment schedule (Payments)
- Data: None
- States: None
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Financial overview (FinOverview)

- Status: New in V2
- Role: Athlete
- Purpose: One place to see what has been paid, what is next and what is held.
- Entry points: Autopay settings (Autopay), Confirmation dialog (ConfirmState), Prototype role switcher (DemoHub), Invoice history (Invoices), Payment confirmation (PaymentConfirmation), Payment methods (PaymentMethods), Payment schedule (Payments), Refund status (RefundStatus), Retry state (RetryState), Transaction history (Transactions), Upcoming payments (UpcomingPayments)
- Actions and destinations: Autopay settings (Autopay), Conversations (Conversations), Deposit return (DepositReturn), Home (Home), Invoice history (Invoices), My trips (MyTrips), Payment methods (PaymentMethods), Payment schedule (Payments), Account (Profile), Refund status (RefundStatus), Search and map (Search), Transaction details (TransactionDetail), Transaction history (Transactions), Upcoming payments (UpcomingPayments)
- Data: Booking balances, next charge, deposit, autopay, recent transactions
- States: Loading skeleton, empty (no bookings), error with retry
- Permissions: Signed in athlete; own bookings only
- Priority: P0
- Scope: Core

### Transaction history (Transactions)

- Status: New in V2
- Role: Athlete
- Purpose: Every charge, hold, refund and scheduled payment, searchable and filterable.
- Entry points: Financial overview (FinOverview), Transaction details (TransactionDetail)
- Actions and destinations: Conversations (Conversations), Financial overview (FinOverview), Home (Home), My trips (MyTrips), Account (Profile), Search and map (Search), Transaction details (TransactionDetail)
- Data: Transactions with date, amount, status, method
- States: Empty search result, loading, error
- Permissions: Own transactions only
- Priority: P0
- Scope: Core

### Transaction details (TransactionDetail)

- Status: New in V2
- Role: Athlete
- Purpose: Line-by-line breakdown of one charge with links to its receipt and booking.
- Entry points: Financial overview (FinOverview), Receipt details and share (ReceiptDetail), Refund request (RefundRequest), Transaction history (Transactions)
- Actions and destinations: Booking confirmed (BookingConfirmed), Receipt details and share (ReceiptDetail), New support request (SupportNew), Transaction history (Transactions)
- Data: Transaction lines, method, reference, booking id
- States: Loading, not found
- Permissions: Own transactions only
- Priority: P1
- Scope: Core

### Upcoming payments (UpcomingPayments)

- Status: New in V2
- Role: Athlete
- Purpose: What will be charged next and when, across all stays.
- Entry points: Active stay (ActiveStay), Financial overview (FinOverview), Notification center (NotificationCenter)
- Actions and destinations: Autopay settings (Autopay), Conversations (Conversations), Financial overview (FinOverview), Home (Home), My trips (MyTrips), Account (Profile), Rent reminder (RentReminder), Search and map (Search)
- Data: Scheduled charges by date
- States: Empty (nothing scheduled), loading
- Permissions: Own bookings
- Priority: P0
- Scope: Core

### Payment methods (PaymentMethods)

- Status: New in V2
- Role: Athlete
- Purpose: Manage saved cards and wallets used for rent and deposits.
- Entry points: Edit or remove payment method (EditPaymentMethod), Financial overview (FinOverview), Payment required (PaymentRequired)
- Actions and destinations: Add a card (AddCard), Conversations (Conversations), Edit or remove payment method (EditPaymentMethod), Financial overview (FinOverview), Home (Home), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: Tokenized payment methods (brand, last4, expiry, default)
- States: Empty (no methods), error
- Permissions: Own methods
- Priority: P0
- Scope: Core

### Edit or remove payment method (EditPaymentMethod)

- Status: New in V2
- Role: Athlete
- Purpose: Update expiry or billing ZIP, set default, or remove a card with a confirmation.
- Entry points: Payment methods (PaymentMethods)
- Actions and destinations: Payment methods (PaymentMethods)
- Data: Payment method
- States: Confirmation required (remove), error
- Permissions: Own methods
- Priority: P1
- Scope: Core

### Autopay settings (Autopay)

- Status: New in V2
- Role: Athlete
- Purpose: Choose automatic or manual payment and see what happens if a charge fails.
- Entry points: Confirmation dialog (ConfirmState), Financial overview (FinOverview), Upcoming payments (UpcomingPayments)
- Actions and destinations: Financial overview (FinOverview)
- Data: Autopay flag, default method
- States: Saved success, error
- Permissions: Own account
- Priority: P1
- Scope: Core

### Invoice history (Invoices)

- Status: New in V2
- Role: Athlete
- Purpose: One invoice per payment period, matching the schedule.
- Entry points: Completed stay (CompletedStay), Financial overview (FinOverview), Invoice details (InvoiceDetail)
- Actions and destinations: Conversations (Conversations), Financial overview (FinOverview), Home (Home), Invoice details (InvoiceDetail), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: Invoices (number, date, amount, status)
- States: Empty, loading
- Permissions: Own invoices
- Priority: P1
- Scope: Core

### Invoice details (InvoiceDetail)

- Status: New in V2
- Role: Athlete
- Purpose: Line items for one period with pay-now option.
- Entry points: Invoice history (Invoices)
- Actions and destinations: Active stay (ActiveStay), Invoice history (Invoices), Payment confirmation (PaymentConfirmation)
- Data: Invoice lines and parties
- States: Paid, due, overdue variants
- Permissions: Own invoices
- Priority: P1
- Scope: Core

### Receipt details and share (ReceiptDetail)

- Status: New in V2
- Role: Athlete
- Purpose: A printable receipt with download, email and share options.
- Entry points: Notification center (NotificationCenter), Payment confirmation (PaymentConfirmation), Transaction details (TransactionDetail)
- Actions and destinations: Transaction details (TransactionDetail)
- Data: Receipt
- States: Generating PDF, error
- Permissions: Own receipts
- Priority: P1
- Scope: Core

### Refund request (RefundRequest)

- Status: New in V2
- Role: Athlete
- Purpose: Ask for money back on a specific charge with a reason.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Refund status (RefundStatus), Transaction details (TransactionDetail)
- Data: Refundable charges, reason, amount
- States: Submitted success, validation errors
- Permissions: Own charges
- Priority: P1
- Scope: Core

### Refund status (RefundStatus)

- Status: New in V2
- Role: Athlete
- Purpose: Track a refund from request to bank.
- Entry points: Financial overview (FinOverview), Refund request (RefundRequest)
- Actions and destinations: Conversations (Conversations), Financial overview (FinOverview), Home (Home), My trips (MyTrips), Account (Profile), Search and map (Search), New support request (SupportNew)
- Data: Refund record and timeline
- States: Pending, approved, rejected, completed
- Permissions: Own refunds
- Priority: P1
- Scope: Core

### Payment confirmation (PaymentConfirmation)

- Status: New in V2
- Role: Athlete
- Purpose: Clear success state after a manual payment.
- Entry points: Invoice details (InvoiceDetail), Payment required (PaymentRequired), App states gallery (StatesGallery)
- Actions and destinations: Financial overview (FinOverview), Receipt details and share (ReceiptDetail)
- Data: Payment result
- States: Success, failure (goes to failed payment)
- Permissions: Own payment
- Priority: P1
- Scope: Core


## Leases and documents

### Lease agreement overview (LeaseOverview)

- Status: New in V2
- Role: Athlete
- Purpose: Status of the stay agreement and who still needs to sign.
- Entry points: Active stay (ActiveStay), Document center (DocumentCenter), Lease amendment (LeaseAmendment), Lease review (LeaseReview), Notification center (NotificationCenter)
- Actions and destinations: Active stay (ActiveStay), Document center (DocumentCenter), Lease review (LeaseReview)
- Data: Agreement metadata, signers, status
- States: Draft, pending, signed, expired, rejected
- Permissions: Parties to the booking
- Priority: P0
- Scope: Core

### Lease review (LeaseReview)

- Status: New in V2
- Role: Athlete
- Purpose: Readable summary of agreement sections before signing.
- Entry points: Accepted booking (BookingAccepted), Booking confirmed (BookingConfirmed), Lease agreement overview (LeaseOverview), Electronic signature (simulated) (LeaseSign)
- Actions and destinations: Lease agreement overview (LeaseOverview), Electronic signature (simulated) (LeaseSign)
- Data: Agreement sections
- States: Loading document, error
- Permissions: Parties to the booking
- Priority: P0
- Scope: Core

### Electronic signature (simulated) (LeaseSign)

- Status: New in V2
- Role: Athlete
- Purpose: Simulated electronic signature.
- Entry points: Lease amendment (LeaseAmendment), Lease review (LeaseReview)
- Actions and destinations: Lease review (LeaseReview), Signature confirmation (LeaseSigned)
- Data: Signer identity, signature capture
- States: Unsigned, signed
- Permissions: Named signer only
- Priority: P0
- Scope: Core

### Signature confirmation (LeaseSigned)

- Status: New in V2
- Role: Athlete
- Purpose: Confirmation that the agreement is fully signed.
- Entry points: Electronic signature (simulated) (LeaseSign)
- Actions and destinations: Document details (DocumentDetail), Trip (Trip)
- Data: Signature record
- States: Success
- Permissions: Signer
- Priority: P0
- Scope: Core

### Pending signature (LeasePending)

- Status: New in V2
- Role: Athlete
- Purpose: Agreement waiting on the other party.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Document center (DocumentCenter)
- Data: Agreement signers and status
- States: Pending, expired
- Permissions: Parties
- Priority: P1
- Scope: Core

### Signed agreements (SignedAgreements)

- Status: New in V2
- Role: Athlete
- Purpose: Archive of everything the athlete has signed.
- Entry points: Document center (DocumentCenter)
- Actions and destinations: Conversations (Conversations), Document center (DocumentCenter), Document details (DocumentDetail), Home (Home), Lease amendment (LeaseAmendment), Terms of Service (LegalDoc), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: Signed documents
- States: Empty
- Permissions: Own documents
- Priority: P1
- Scope: Core

### Lease amendment (LeaseAmendment)

- Status: New in V2
- Role: Athlete
- Purpose: A change to a signed agreement, shown as a clear before and after.
- Entry points: Document center (DocumentCenter), Extension approval (ExtensionApproved), Signed agreements (SignedAgreements), Upcoming departures (UpcomingDepartures)
- Actions and destinations: Extension rejection (ExtensionRejected), Lease agreement overview (LeaseOverview), Electronic signature (simulated) (LeaseSign)
- Data: Amendment diff
- States: Draft, pending, signed, rejected
- Permissions: Parties
- Priority: P1
- Scope: Core

### Extension approval (ExtensionApproved)

- Status: New in V2
- Role: Athlete
- Purpose: Host approved an extension; next step is signing.
- Entry points: Change booking dates (ChangeDates), Extend stay (ExtendStay)
- Actions and destinations: Lease amendment (LeaseAmendment)
- Data: Extension decision
- States: Approved
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Extension rejection (ExtensionRejected)

- Status: New in V2
- Role: Athlete
- Purpose: Host declined; offers alternatives.
- Entry points: Lease amendment (LeaseAmendment)
- Actions and destinations: Active stay (ActiveStay), Listing detail (Listing), Search and map (Search)
- Data: Decision, alternatives
- States: Rejected
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Document center (DocumentCenter)

- Status: New in V2
- Role: Athlete
- Purpose: Every agreement and uploaded document with draft, pending, signed, expired and rejected states.
- Entry points: Prototype role switcher (DemoHub), Expiring document notice (DocExpiring), Document details (DocumentDetail), Document upload (DocumentUpload), Lease agreement overview (LeaseOverview), Pending signature (LeasePending), Signed agreements (SignedAgreements)
- Actions and destinations: Conversations (Conversations), Expiring document notice (DocExpiring), Document details (DocumentDetail), Document upload (DocumentUpload), Home (Home), Lease amendment (LeaseAmendment), Lease agreement overview (LeaseOverview), My trips (MyTrips), Account (Profile), Search and map (Search), Signed agreements (SignedAgreements)
- Data: Documents with status
- States: Empty per tab
- Permissions: Own documents
- Priority: P0
- Scope: Core

### Document details (DocumentDetail)

- Status: New in V2
- Role: Athlete
- Purpose: Preview a document with status and retention.
- Entry points: Document center (DocumentCenter), Signature confirmation (LeaseSigned), Signed agreements (SignedAgreements)
- Actions and destinations: Document center (DocumentCenter)
- Data: Document file and metadata
- States: Loading preview, unavailable
- Permissions: Owner or signer
- Priority: P1
- Scope: Core

### Document upload (DocumentUpload)

- Status: New in V2
- Role: Athlete
- Purpose: Add insurance, ID or other documents with an expiry date.
- Entry points: Restricted account (AccountRestricted), Disputed booking (DisputedBooking), Expiring document notice (DocExpiring), Document center (DocumentCenter)
- Actions and destinations: Document center (DocumentCenter)
- Data: File, type, expiry
- States: Uploading, failed, too large
- Permissions: Own account
- Priority: P1
- Scope: Core

### Expiring document notice (DocExpiring)

- Status: New in V2
- Role: Athlete
- Purpose: Prompt to replace a document before it lapses.
- Entry points: Document center (DocumentCenter), Identity document management (IDDocuments)
- Actions and destinations: Document center (DocumentCenter), Document upload (DocumentUpload)
- Data: Document expiry
- States: Expiring, expired
- Permissions: Owner
- Priority: P1
- Scope: Core


## Living there

### Check-in details unlocked (CheckInDetails)

- Status: Original V1 (V1 ref 46)
- Role: Athlete
- Purpose: Address and door code unlocked.
- Entry points: Active stay (ActiveStay), Notification center (NotificationCenter), No connection (Offline), New move-in coordination (RelocMoveIn)
- Actions and destinations: Move-in checklist (MoveIn), Trip (Trip)
- Data: Check-in details
- States: Locked
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Move-in checklist (MoveIn)

- Status: Original V1 (V1 ref 16b)
- Role: Athlete
- Purpose: Move-in checklist with photos.
- Entry points: Check-in details unlocked (CheckInDetails), Trip (Trip)
- Actions and destinations: Help (Support), Trip (Trip)
- Data: Photos
- States: None
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Move-out checklist (MoveOut)

- Status: Original V1 (V1 ref 58)
- Role: Athlete
- Purpose: Move-out checklist with photos.
- Entry points: Disputed booking (DisputedBooking), Move-out coordination (RelocMoveOut)
- Actions and destinations: Trip (Trip)
- Data: Photos
- States: None
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Review your stay (Review)

- Status: Original V1 (V1 ref 16c)
- Role: Athlete
- Purpose: Review the stay.
- Entry points: Completed stay (CompletedStay), Relocation completed (RelocCompleted), Trip (Trip)
- Actions and destinations: Trip (Trip)
- Data: Rating
- States: None
- Permissions: Booking athlete
- Priority: P2
- Scope: Core

### Trip (Trip)

- Status: Improved in V2 (V1 ref 13)
- Role: Athlete
- Purpose: Upcoming or active trip hub.
- Entry points: Accepted booking (BookingAccepted), Booking confirmed (BookingConfirmed), Cancel booking (CancelBooking), Change booking dates (ChangeDates), Check-in details unlocked (CheckInDetails), Deposit return (DepositReturn), Early move-out confirmed (EarlyExitConfirm), House rules and strikes (HouseRules), Messages (Inbox), Signature confirmation (LeaseSigned), Move-in checklist (MoveIn), Move-out checklist (MoveOut), My trips (MyTrips), Payment didn't go through (PaymentFailed), Payment schedule (Payments), Refund estimate (RefundEstimate), Emergency relocation request (RelocEmergency), Relocation dashboard (RelocationDashboard), Request sent (Requested), Review your stay (Review), Strike notice (StrikeNotice), Help (Support)
- Actions and destinations: Conversations (Conversations), Home (Home), Move-in checklist (MoveIn), My trips (MyTrips), Payment schedule (Payments), Account (Profile), Review your stay (Review), Search and map (Search), Help (Support)
- Data: Booking
- States: None
- Permissions: Booking athlete
- Priority: P0
- Scope: Core
- V2 changes: Removed invented 24/7 claim; Tab bar now opens My trips and Inbox; Inbox link


## Maintenance

### File a damage claim (DamageClaim)

- Status: Original V1 (V1 ref 63)
- Role: Host
- Purpose: File a damage claim.
- Entry points: Protection claim (ProtectClaim)
- Actions and destinations: Payouts (Payouts)
- Data: Claim
- States: None
- Permissions: Host
- Priority: P1
- Scope: Core

### Report an urgent issue (UrgentIssue)

- Status: Improved in V2 (V1 ref 55)
- Role: Athlete
- Purpose: Report an urgent home issue.
- Entry points: Maintenance dashboard (MaintDashboard), Maintenance mode (MaintenanceMode), Help (Support)
- Actions and destinations: Messages (Inbox), Help (Support)
- Data: Issue
- States: None
- Permissions: Booking athlete
- Priority: P0
- Scope: Core
- V2 changes: Removed invented response time guarantee

### Maintenance dashboard (MaintDashboard)

- Status: New in V2
- Role: Athlete
- Purpose: All maintenance requests for the current stay, open and closed.
- Entry points: Active stay (ActiveStay), Create request: issue category (MaintCategory), Maintenance request details (MaintDetail), Maintenance history (MaintHistory), Athlete resolution confirmation (ResolutionConfirm)
- Actions and destinations: Active stay (ActiveStay), Conversations (Conversations), Home (Home), Create request: issue category (MaintCategory), Maintenance request details (MaintDetail), Maintenance history (MaintHistory), My trips (MyTrips), Account (Profile), Search and map (Search), Report an urgent issue (UrgentIssue)
- Data: Maintenance requests
- States: Empty (no requests), loading
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Create request: issue category (MaintCategory)

- Status: New in V2
- Role: Athlete
- Purpose: Pick the kind of problem to route it correctly.
- Entry points: Maintenance dashboard (MaintDashboard), Create request: describe issue (MaintDescribe)
- Actions and destinations: Maintenance dashboard (MaintDashboard), Create request: describe issue (MaintDescribe)
- Data: Category list
- States: None
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Create request: describe issue (MaintDescribe)

- Status: New in V2
- Role: Athlete
- Purpose: Title, description and location of the issue.
- Entry points: Create request: issue category (MaintCategory), Create request: attach photos (MaintPhotos)
- Actions and destinations: Create request: issue category (MaintCategory), Create request: attach photos (MaintPhotos)
- Data: Request draft
- States: Validation
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Create request: attach photos (MaintPhotos)

- Status: New in V2
- Role: Athlete
- Purpose: Attach photos to a request.
- Entry points: Create request: describe issue (MaintDescribe), Create request: urgency (MaintUrgency)
- Actions and destinations: Create request: describe issue (MaintDescribe), Create request: urgency (MaintUrgency)
- Data: Photo uploads
- States: Uploading, failed
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Create request: urgency (MaintUrgency)

- Status: New in V2
- Role: Athlete
- Purpose: Separate routine maintenance from urgent safety issues.
- Entry points: Create request: attach photos (MaintPhotos)
- Actions and destinations: Create request: attach photos (MaintPhotos), Request submitted (MaintSubmitted)
- Data: Urgency, entry permission
- States: Validation
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Request submitted (MaintSubmitted)

- Status: New in V2
- Role: Athlete
- Purpose: Confirms the request was sent and what happens next.
- Entry points: Create request: urgency (MaintUrgency)
- Actions and destinations: Active stay (ActiveStay), Maintenance request details (MaintDetail)
- Data: Request id
- States: Success
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Maintenance request details (MaintDetail)

- Status: New in V2
- Role: Athlete
- Purpose: Everything about one request.
- Entry points: Appointment scheduling (MaintAppointment), Maintenance dashboard (MaintDashboard), Request submitted (MaintSubmitted), Maintenance status timeline (MaintTimeline), Reopen unresolved issue (ReopenIssue)
- Actions and destinations: Conversations (Conversations), Home (Home), Messages (Inbox), Appointment scheduling (MaintAppointment), Maintenance dashboard (MaintDashboard), Maintenance status timeline (MaintTimeline), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: Request, provider, appointment
- States: Loading, closed
- Permissions: Booking athlete and host
- Priority: P0
- Scope: Core

### Maintenance status timeline (MaintTimeline)

- Status: New in V2
- Role: Athlete
- Purpose: Step-by-step history and what's next.
- Entry points: Maintenance request details (MaintDetail)
- Actions and destinations: Maintenance request details (MaintDetail)
- Data: Request events
- States: None
- Permissions: Booking athlete and host
- Priority: P1
- Scope: Core

### Appointment scheduling (MaintAppointment)

- Status: New in V2
- Role: Athlete
- Purpose: Choose from offered appointment times.
- Entry points: Maintenance request details (MaintDetail)
- Actions and destinations: Messages (Inbox), Maintenance request details (MaintDetail)
- Data: Offered slots
- States: No slots, confirmed
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Host maintenance inbox (HostMaintInbox)

- Status: New in V2
- Role: Host
- Purpose: Host's queue of tenant requests by state, urgent first.
- Entry points: Assign maintenance provider (AssignProvider), Prototype role switcher (DemoHub), Mark issue resolved (MarkResolved)
- Actions and destinations: Assign maintenance provider (AssignProvider), Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Mark issue resolved (MarkResolved), Property portfolio (Portfolio), Account (Profile)
- Data: Requests across properties
- States: Empty
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Assign maintenance provider (AssignProvider)

- Status: New in V2
- Role: Host
- Purpose: Assign a provider and offer visit times.
- Entry points: Host maintenance inbox (HostMaintInbox)
- Actions and destinations: Host maintenance inbox (HostMaintInbox)
- Data: Host providers, request
- States: None
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Mark issue resolved (MarkResolved)

- Status: New in V2
- Role: Host
- Purpose: Close a request with notes and after photos.
- Entry points: Host maintenance inbox (HostMaintInbox)
- Actions and destinations: Host maintenance inbox (HostMaintInbox)
- Data: Resolution note, photos
- States: None
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Athlete resolution confirmation (ResolutionConfirm)

- Status: New in V2
- Role: Athlete
- Purpose: Tenant confirms the fix or reopens.
- Entry points: Reopen unresolved issue (ReopenIssue)
- Actions and destinations: Maintenance dashboard (MaintDashboard), Maintenance history (MaintHistory), Reopen unresolved issue (ReopenIssue)
- Data: Resolution
- States: Confirmed, reopened
- Permissions: Booking athlete
- Priority: P0
- Scope: Core

### Reopen unresolved issue (ReopenIssue)

- Status: New in V2
- Role: Athlete
- Purpose: Send a request back when the fix didn't work.
- Entry points: Athlete resolution confirmation (ResolutionConfirm)
- Actions and destinations: Maintenance request details (MaintDetail), Athlete resolution confirmation (ResolutionConfirm)
- Data: Reopen note, photos
- States: None
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Maintenance history (MaintHistory)

- Status: New in V2
- Role: Athlete
- Purpose: Closed requests for the stay.
- Entry points: Maintenance dashboard (MaintDashboard), Athlete resolution confirmation (ResolutionConfirm)
- Actions and destinations: Conversations (Conversations), Home (Home), Maintenance dashboard (MaintDashboard), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: Closed requests
- States: Empty
- Permissions: Booking athlete and host
- Priority: P2
- Scope: Core


## Relocation

### Traded or released (EarlyExit)

- Status: Improved in V2 (V1 ref 53)
- Role: Athlete
- Purpose: Traded or released: end the stay early.
- Entry points: Help (Support), Trade or release relocation (team) (TeamTradeReloc)
- Actions and destinations: Early move-out confirmed (EarlyExitConfirm), Help (Support)
- Data: None
- States: Terms pending
- Permissions: Booking athlete
- Priority: P0
- Scope: Core
- V2 changes: Pending pill for early exit terms

### Early move-out confirmed (EarlyExitConfirm)

- Status: Original V1 (V1 ref 54)
- Role: Athlete
- Purpose: Early move-out confirmed.
- Entry points: Traded or released (EarlyExit)
- Actions and destinations: Search and map (Search), Trip (Trip)
- Data: None
- States: None
- Permissions: Booking athlete
- Priority: P1
- Scope: Core

### Relocation dashboard (RelocationDashboard)

- Status: New in V2
- Role: Athlete
- Purpose: One place to follow a trade or release move end to end.
- Entry points: Active stay (ActiveStay), Cancel booking (CancelBooking), Prototype role switcher (DemoHub), New move-in coordination (RelocMoveIn), Move-out coordination (RelocMoveOut), Relocation services (RelocServices), Relocation status (RelocationStatus)
- Actions and destinations: Conversations (Conversations), Home (Home), My trips (MyTrips), Account (Profile), New move-in coordination (RelocMoveIn), Move-out coordination (RelocMoveOut), Recommended housing (RelocRecommended), Relocation services (RelocServices), Search and map (Search), Trip (Trip)
- Data: Relocation case, both bookings
- States: No active relocation, pending approval, completed
- Permissions: Athlete; authorized team staff
- Priority: P0
- Scope: Core

### Upcoming relocation (RelocUpcoming)

- Status: New in V2
- Role: Athlete
- Purpose: Planned end-of-season move with a head start on the next home.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Extend stay (ExtendStay), My trips (MyTrips), Destination city (RelocCity)
- Data: Booking end date
- States: None
- Permissions: Athlete
- Priority: P2
- Scope: Core

### Emergency relocation request (RelocEmergency)

- Status: New in V2
- Role: Athlete
- Purpose: Entry for an urgent trade or release move.
- Entry points: Relocation reason (RelocReason)
- Actions and destinations: Relocation reason (RelocReason), New support request (SupportNew), Trip (Trip)
- Data: None
- States: None
- Permissions: Athlete with active booking
- Priority: P0
- Scope: Core

### Relocation reason (RelocReason)

- Status: New in V2
- Role: Athlete
- Purpose: Capture why the athlete is moving.
- Entry points: Destination city (RelocCity), Emergency relocation request (RelocEmergency)
- Actions and destinations: Destination city (RelocCity), Emergency relocation request (RelocEmergency)
- Data: Reason, new team
- States: None
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Destination city (RelocCity)

- Status: New in V2
- Role: Athlete
- Purpose: Pick the new city or facility.
- Entry points: Move date (RelocDate), Relocation reason (RelocReason), Upcoming relocation (RelocUpcoming)
- Actions and destinations: Move date (RelocDate), Relocation reason (RelocReason)
- Data: Cities with inventory
- States: No homes in city
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Move date (RelocDate)

- Status: New in V2
- Role: Athlete
- Purpose: Choose move-out and move-in dates.
- Entry points: Destination city (RelocCity), Recommended housing (RelocRecommended)
- Actions and destinations: Destination city (RelocCity), Recommended housing (RelocRecommended)
- Data: Dates
- States: None
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Recommended housing (RelocRecommended)

- Status: New in V2
- Role: Athlete
- Purpose: Homes ready for the move date, nearest first.
- Entry points: Move date (RelocDate), Current lease review (RelocLeaseReview), Relocation dashboard (RelocationDashboard)
- Actions and destinations: Property comparison (CompareListings), Listing detail (Listing), Move date (RelocDate), Current lease review (RelocLeaseReview)
- Data: Matching listings
- States: None available
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Current lease review (RelocLeaseReview)

- Status: New in V2
- Role: Athlete
- Purpose: What happens to the current agreement, with unset terms marked.
- Entry points: Recommended housing (RelocRecommended), Relocation approval (RelocationApproval)
- Actions and destinations: Recommended housing (RelocRecommended), Relocation approval (RelocationApproval)
- Data: Agreement, payments
- States: None
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Relocation approval (RelocationApproval)

- Status: New in V2
- Role: Athlete
- Purpose: Final review before the team and hosts are asked.
- Entry points: Current lease review (RelocLeaseReview)
- Actions and destinations: Current lease review (RelocLeaseReview), Relocation status (RelocationStatus)
- Data: Relocation request
- States: Sending, failed
- Permissions: Athlete
- Priority: P0
- Scope: Core

### Relocation status (RelocationStatus)

- Status: New in V2
- Role: Athlete
- Purpose: Where the relocation request stands.
- Entry points: Relocation approval (RelocationApproval), Emergency relocation (team) (TeamEmergencyReloc)
- Actions and destinations: Relocation dashboard (RelocationDashboard), New support request (SupportNew)
- Data: Case status
- States: Pending, approved, declined
- Permissions: Athlete; team staff
- Priority: P0
- Scope: Core

### Move-out coordination (RelocMoveOut)

- Status: New in V2
- Role: Athlete
- Purpose: Steps to leave the current home cleanly.
- Entry points: Relocation dashboard (RelocationDashboard)
- Actions and destinations: Move-out checklist (MoveOut), Relocation dashboard (RelocationDashboard)
- Data: Move-out plan
- States: None
- Permissions: Athlete; host
- Priority: P1
- Scope: Core

### New move-in coordination (RelocMoveIn)

- Status: New in V2
- Role: Athlete
- Purpose: Arrival plan for the new home.
- Entry points: Relocation dashboard (RelocationDashboard)
- Actions and destinations: Check-in details unlocked (CheckInDetails), Relocation dashboard (RelocationDashboard)
- Data: Check-in details
- States: Locked until confirmed
- Permissions: Athlete
- Priority: P1
- Scope: Core

### Relocation completed (RelocCompleted)

- Status: New in V2
- Role: Athlete
- Purpose: Wrap-up after both moves finish.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Active stay (ActiveStay), Review your stay (Review)
- Data: Case summary
- States: None
- Permissions: Athlete
- Priority: P1
- Scope: Core

### Relocation services (RelocServices)

- Status: New in V2
- Role: Athlete
- Purpose: Hub for possible future move services.
- Entry points: Relocation concierge (RelocConcierge), Furnishing (RelocFurnishing), Internet setup (RelocInternet), Local services (RelocLocal), Moving help (RelocMoving), Utilities setup (RelocUtilities), Relocation dashboard (RelocationDashboard)
- Actions and destinations: Relocation concierge (RelocConcierge), Furnishing (RelocFurnishing), Internet setup (RelocInternet), Local services (RelocLocal), Moving help (RelocMoving), Utilities setup (RelocUtilities), Relocation dashboard (RelocationDashboard)
- Data: None
- States: None
- Permissions: Athlete
- Priority: P3
- Scope: Future

### Furnishing (RelocFurnishing)

- Status: New in V2
- Role: Athlete
- Purpose: Future service concept: rent furniture for unfurnished homes.
- Entry points: Relocation services (RelocServices)
- Actions and destinations: Relocation services (RelocServices)
- Data: None
- States: None
- Permissions: Athlete
- Priority: P3
- Scope: Future

### Moving help (RelocMoving)

- Status: New in V2
- Role: Athlete
- Purpose: Future service concept: packers and movers between cities.
- Entry points: Relocation services (RelocServices)
- Actions and destinations: Relocation services (RelocServices)
- Data: None
- States: None
- Permissions: Athlete
- Priority: P3
- Scope: Future

### Utilities setup (RelocUtilities)

- Status: New in V2
- Role: Athlete
- Purpose: Future service concept: power, water and trash in your name.
- Entry points: Relocation services (RelocServices)
- Actions and destinations: Relocation services (RelocServices)
- Data: None
- States: None
- Permissions: Athlete
- Priority: P3
- Scope: Future

### Internet setup (RelocInternet)

- Status: New in V2
- Role: Athlete
- Purpose: Future service concept: fast internet before you arrive.
- Entry points: Relocation services (RelocServices)
- Actions and destinations: Relocation services (RelocServices)
- Data: None
- States: None
- Permissions: Athlete
- Priority: P3
- Scope: Future

### Local services (RelocLocal)

- Status: New in V2
- Role: Athlete
- Purpose: Future service concept: cleaners, trainers, chefs nearby.
- Entry points: Relocation services (RelocServices)
- Actions and destinations: Relocation services (RelocServices)
- Data: None
- States: None
- Permissions: Athlete
- Priority: P3
- Scope: Future

### Relocation concierge (RelocConcierge)

- Status: New in V2
- Role: Athlete
- Purpose: Future service concept: one person who handles the whole move.
- Entry points: Relocation services (RelocServices)
- Actions and destinations: Relocation services (RelocServices)
- Data: None
- States: None
- Permissions: Athlete
- Priority: P3
- Scope: Future


## Host property management

### Decline with a reason (DeclineReason)

- Status: Original V1 (V1 ref 62)
- Role: Host
- Purpose: Decline a request with a reason.
- Entry points: Booking request (HostRequest)
- Actions and destinations: Host today (HostHome), Booking request (HostRequest)
- Data: None
- States: None
- Permissions: Host
- Priority: P1
- Scope: Core

### Host agreements (HostAgreements)

- Status: Original V1 (V1 ref 59)
- Role: Host
- Purpose: Host agreements.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Terms of Service (LegalDoc), Create account (SignUp)
- Data: None
- States: None
- Permissions: Host
- Priority: P0
- Scope: Core

### Host today (HostHome)

- Status: Improved in V2 (V1 ref 18)
- Role: Host
- Purpose: Host today: requests and listings.
- Entry points: Set up payouts (ConnectPayouts), Current tenants (CurrentTenants), Decline with a reason (DeclineReason), Prototype role switcher (DemoHub), Earnings transaction history (EarningsHistory), Host earnings overview (HostEarnings), Host maintenance inbox (HostMaintInbox), Property performance overview (HostPerformance), Booking request (HostRequest), Upcoming reservations (HostReservations), Host review management (HostReviews), Listing approval status (ListingApprovalStatus), Listing editor (ListingEditor), Payout details (PayoutDetail), Payouts (Payouts), Property portfolio (Portfolio), Account (Profile), Individual property dashboard (PropertyDashboard), Upcoming departures (UpcomingDepartures)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Booking request (HostRequest), Listing editor (ListingEditor), Property portfolio (Portfolio), Account (Profile)
- Data: Requests, listings
- States: None
- Permissions: Host
- Priority: P0
- Scope: Core
- V2 changes: Host tab bar matches V2 (Properties, Inbox, Earnings, Profile); Illustrated thumbnails replace empty photo boxes

### Booking request (HostRequest)

- Status: Improved in V2 (V1 ref 19)
- Role: Host
- Purpose: Review a booking request.
- Entry points: Decline with a reason (DeclineReason), Host today (HostHome), Upcoming reservations (HostReservations)
- Actions and destinations: Decline with a reason (DeclineReason), Host today (HostHome)
- Data: Request
- States: None
- Permissions: Host
- Priority: P0
- Scope: Core
- V2 changes: Fictional team name instead of placeholder

### Listing editor (ListingEditor)

- Status: Original V1 (V1 ref 20)
- Role: Host
- Purpose: Create or edit a listing.
- Entry points: Host today (HostHome), Listing preview (ListingPreview), Proof of ownership (OwnershipProof), Property portfolio (Portfolio)
- Actions and destinations: Host today (HostHome)
- Data: Listing
- States: None
- Permissions: Host
- Priority: P0
- Scope: Core

### Property portfolio (Portfolio)

- Status: New in V2
- Role: Host
- Purpose: All of a host's properties with status at a glance.
- Entry points: Current tenants (CurrentTenants), Prototype role switcher (DemoHub), Earnings transaction history (EarningsHistory), Host earnings overview (HostEarnings), Host today (HostHome), Host maintenance inbox (HostMaintInbox), Property performance overview (HostPerformance), Upcoming reservations (HostReservations), Host review management (HostReviews), Listing approval status (ListingApprovalStatus), Listing rejection and correction (ListingCorrection), Payout details (PayoutDetail), Payouts (Payouts), Individual property dashboard (PropertyDashboard), Upcoming departures (UpcomingDepartures)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Property performance overview (HostPerformance), Listing approval status (ListingApprovalStatus), Listing editor (ListingEditor), Account (Profile), Individual property dashboard (PropertyDashboard)
- Data: Host properties and status
- States: Empty (first property CTA), loading
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Property performance overview (HostPerformance)

- Status: New in V2
- Role: Host
- Purpose: Earnings by month and key performance numbers across properties.
- Entry points: Host review management (HostReviews), Property portfolio (Portfolio)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Host review management (HostReviews), Property portfolio (Portfolio), Account (Profile)
- Data: Payout schedule, occupancy, response time, ratings
- States: Empty (no bookings yet)
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Individual property dashboard (PropertyDashboard)

- Status: New in V2
- Role: Host
- Purpose: Everything about one property: status, money, tenant, availability.
- Entry points: Property availability calendar (AvailabilityCal), Listing status management (ListingStatus), Property photo management (PhotoManager), Property portfolio (Portfolio), Property pricing management (PricingManagement)
- Actions and destinations: Property availability calendar (AvailabilityCal), Conversations (Conversations), Current tenants (CurrentTenants), Host earnings overview (HostEarnings), Host today (HostHome), Listing status management (ListingStatus), Payout details (PayoutDetail), Property photo management (PhotoManager), Property portfolio (Portfolio), Property pricing management (PricingManagement), Account (Profile), Upcoming departures (UpcomingDepartures)
- Data: Property, bookings, payouts, availability
- States: Loading
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Listing status management (ListingStatus)

- Status: New in V2
- Role: Host
- Purpose: Switch a listing between live, paused and unlisted with confirmation.
- Entry points: Individual property dashboard (PropertyDashboard)
- Actions and destinations: Individual property dashboard (PropertyDashboard)
- Data: Listing status
- States: Confirmation required, error
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Property availability calendar (AvailabilityCal)

- Status: New in V2
- Role: Host
- Purpose: Month view of booked, blocked and open nights.
- Entry points: Block unavailable dates (BlockDates), Edit availability (EditAvailability), Individual property dashboard (PropertyDashboard)
- Actions and destinations: Block unavailable dates (BlockDates), Edit availability (EditAvailability), Individual property dashboard (PropertyDashboard)
- Data: Availability by night
- States: Loading month
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Block unavailable dates (BlockDates)

- Status: New in V2
- Role: Host
- Purpose: Block specific nights for personal use or repairs.
- Entry points: Property availability calendar (AvailabilityCal)
- Actions and destinations: Property availability calendar (AvailabilityCal)
- Data: Date range, reason
- States: Conflict with a booking (error)
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Edit availability (EditAvailability)

- Status: New in V2
- Role: Host
- Purpose: Set stay length, notice and availability window.
- Entry points: Property availability calendar (AvailabilityCal)
- Actions and destinations: Property availability calendar (AvailabilityCal)
- Data: Availability rules
- States: Saved, validation
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Upcoming reservations (HostReservations)

- Status: New in V2
- Role: Host
- Purpose: Upcoming confirmed and requested stays.
- Entry points: Booking financials (host) (HostBookingFinance)
- Actions and destinations: Conversations (Conversations), Booking financials (host) (HostBookingFinance), Host earnings overview (HostEarnings), Host today (HostHome), Booking request (HostRequest), Property portfolio (Portfolio), Account (Profile)
- Data: Bookings for host's properties
- States: Empty
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Booking financials (host) (HostBookingFinance)

- Status: New in V2
- Role: Host
- Purpose: Total booking value, first payment, host fees and expected payout for one booking.
- Entry points: Upcoming reservations (HostReservations)
- Actions and destinations: Upcoming reservations (HostReservations)
- Data: Booking finance from central model
- States: Loading
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Current tenants (CurrentTenants)

- Status: New in V2
- Role: Host
- Purpose: Who is living in each property right now.
- Entry points: Tenant details (host) (HostTenant), Individual property dashboard (PropertyDashboard)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Tenant details (host) (HostTenant), Property portfolio (Portfolio), Account (Profile)
- Data: Active bookings
- States: Empty
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Tenant details (host) (HostTenant)

- Status: New in V2
- Role: Host
- Purpose: A confirmed tenant's verification and stay status.
- Entry points: Current tenants (CurrentTenants), Upcoming departures (UpcomingDepartures)
- Actions and destinations: Conversations (Conversations), Current tenants (CurrentTenants), Report user (ReportUser)
- Data: Tenant profile (limited)
- States: None
- Permissions: Host of an active booking
- Priority: P1
- Scope: Core

### Upcoming departures (UpcomingDepartures)

- Status: New in V2
- Role: Host
- Purpose: Who is leaving soon and what the host needs to do.
- Entry points: Individual property dashboard (PropertyDashboard)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Tenant details (host) (HostTenant), Lease amendment (LeaseAmendment), Property portfolio (Portfolio), Account (Profile)
- Data: Upcoming move-outs
- States: Empty
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Property pricing management (PricingManagement)

- Status: New in V2
- Role: Host
- Purpose: Set monthly price and see fees and take-home before saving.
- Entry points: Individual property dashboard (PropertyDashboard)
- Actions and destinations: Individual property dashboard (PropertyDashboard)
- Data: Price, fee rates
- States: Validation, saved
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Listing preview (ListingPreview)

- Status: New in V2
- Role: Host
- Purpose: See the listing exactly as a player will.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Listing approval status (ListingApprovalStatus), Listing editor (ListingEditor)
- Data: Draft listing
- States: Missing required fields
- Permissions: Property owner
- Priority: P1
- Scope: Core

### Listing approval status (ListingApprovalStatus)

- Status: New in V2
- Role: Host
- Purpose: Where a submitted listing is in ProKribs review.
- Entry points: Listing preview (ListingPreview), Property portfolio (Portfolio)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Property portfolio (Portfolio), Account (Profile)
- Data: Listing review status
- States: Under review, approved, needs changes
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Listing rejection and correction (ListingCorrection)

- Status: New in V2
- Role: Host
- Purpose: Exactly what to fix after a listing is sent back.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Property photo management (PhotoManager), Property portfolio (Portfolio)
- Data: Review notes per section
- States: Rejected, resubmitted
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Property photo management (PhotoManager)

- Status: New in V2
- Role: Host
- Purpose: Add, order and remove listing photos.
- Entry points: Listing rejection and correction (ListingCorrection), Individual property dashboard (PropertyDashboard)
- Actions and destinations: Individual property dashboard (PropertyDashboard)
- Data: Photo set
- States: Uploading, below minimum
- Permissions: Property owner
- Priority: P0
- Scope: Core

### Host earnings overview (HostEarnings)

- Status: New in V2
- Role: Host
- Purpose: Total, paid and scheduled earnings by year.
- Entry points: Current tenants (CurrentTenants), Prototype role switcher (DemoHub), Earnings transaction history (EarningsHistory), Host today (HostHome), Host maintenance inbox (HostMaintInbox), Property performance overview (HostPerformance), Upcoming reservations (HostReservations), Host review management (HostReviews), Listing approval status (ListingApprovalStatus), Payout details (PayoutDetail), Payout failure (PayoutFailure), Payouts (Payouts), Property portfolio (Portfolio), Individual property dashboard (PropertyDashboard), Upcoming departures (UpcomingDepartures)
- Actions and destinations: Set up payouts (ConnectPayouts), Conversations (Conversations), Earnings transaction history (EarningsHistory), Host today (HostHome), Payouts (Payouts), Property portfolio (Portfolio), Account (Profile)
- Data: Payouts and fees
- States: Empty
- Permissions: Host
- Priority: P0
- Scope: Core

### Earnings transaction history (EarningsHistory)

- Status: New in V2
- Role: Host
- Purpose: Every payout and fee line.
- Entry points: Host earnings overview (HostEarnings), Payout details (PayoutDetail)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Payout details (PayoutDetail), Property portfolio (Portfolio), Account (Profile)
- Data: Payout ledger
- States: Empty, loading
- Permissions: Host
- Priority: P1
- Scope: Core

### Payout details (PayoutDetail)

- Status: New in V2
- Role: Host
- Purpose: How a single payout was calculated.
- Entry points: Earnings transaction history (EarningsHistory), Individual property dashboard (PropertyDashboard)
- Actions and destinations: Conversations (Conversations), Earnings transaction history (EarningsHistory), Host earnings overview (HostEarnings), Host today (HostHome), Property portfolio (Portfolio), Account (Profile)
- Data: Payout record
- States: None
- Permissions: Host
- Priority: P1
- Scope: Core

### Payout failure (PayoutFailure)

- Status: New in V2
- Role: Host
- Purpose: Payout failed, why, and how to fix it.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Set up payouts (ConnectPayouts), Host earnings overview (HostEarnings), New support request (SupportNew)
- Data: Payout failure reason
- States: Failed, retried
- Permissions: Host
- Priority: P0
- Scope: Core

### Host review management (HostReviews)

- Status: New in V2
- Role: Host
- Purpose: All reviews and which ones still need a reply.
- Entry points: Property performance overview (HostPerformance), Respond to a review (RespondReview)
- Actions and destinations: Conversations (Conversations), Host earnings overview (HostEarnings), Host today (HostHome), Property performance overview (HostPerformance), Property portfolio (Portfolio), Account (Profile), Respond to a review (RespondReview)
- Data: Reviews
- States: Empty
- Permissions: Host
- Priority: P2
- Scope: Core

### Respond to a review (RespondReview)

- Status: New in V2
- Role: Host
- Purpose: Write a public reply to a review.
- Entry points: Host review management (HostReviews)
- Actions and destinations: Host review management (HostReviews)
- Data: Review
- States: Posted
- Permissions: Host of the reviewed stay
- Priority: P2
- Scope: Core


## Team housing portal

### Team housing (TeamHousing)

- Status: Improved in V2 (V1 ref 22)
- Role: Team housing coordinator
- Purpose: Roster housing status.
- Entry points: Housing activity overview (TeamActivity), Budget allocation per athlete (TeamAllocation), Upcoming arrivals (TeamArrivals), Housing assignment details (TeamAssignmentDetail), Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Athlete housing history (TeamAthleteHistory), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Upcoming departures (TeamDepartures), Monthly housing expenses (TeamExpenses), Add or invite athlete (TeamInviteAthlete), Team invoice history (TeamInvoices), Upcoming move-in (TeamMoveIn), Pending approvals (TeamPending), Pending athlete invitation (TeamPendingInvite), Relocation alerts (TeamRelocAlerts), Remove athlete from roster (TeamRemoveAthlete), Search properties for athletes (TeamSearch), Team settings (TeamSettings), Team staff directory (TeamStaff)
- Actions and destinations: Add or invite athlete (TeamInviteAthlete)
- Data: Roster status
- States: None
- Permissions: Team housing coordinator
- Priority: P0
- Scope: Core
- V2 changes: Fictional team name instead of placeholder; Invite button opens the invite flow

### Team staff invite (TeamInvite)

- Status: Improved in V2 (V1 ref 40)
- Role: Athlete
- Purpose: Accept a team staff invite.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Welcome (Main), Create account (SignUp)
- Data: None
- States: None
- Permissions: Invitee
- Priority: P1
- Scope: Core
- V2 changes: Fictional team name instead of placeholder

### Team dashboard (TeamDashboard)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Season snapshot: who is housed, what needs approval, budget and alerts.
- Entry points: Prototype role switcher (DemoHub), Rejected state (RejectedState), Housing activity overview (TeamActivity), Budget allocation per athlete (TeamAllocation), Team approval (TeamApproval), Upcoming arrivals (TeamArrivals), Housing assignment details (TeamAssignmentDetail), Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Athlete housing history (TeamAthleteHistory), Team housing budget (TeamBudget), Upcoming departures (TeamDepartures), Monthly housing expenses (TeamExpenses), Team invoice history (TeamInvoices), Upcoming move-in (TeamMoveIn), Pending approvals (TeamPending), Relocation alerts (TeamRelocAlerts), Search properties for athletes (TeamSearch), Team settings (TeamSettings), Team staff directory (TeamStaff)
- Actions and destinations: Housing activity overview (TeamActivity), Team approval (TeamApproval), Upcoming arrivals (TeamArrivals), Housing assignment details (TeamAssignmentDetail), Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team housing (TeamHousing), Pending approvals (TeamPending), Relocation alerts (TeamRelocAlerts), Team settings (TeamSettings)
- Data: Roster housing counts, approvals, budget, alerts
- States: Loading, empty roster
- Permissions: Team coordinator; own team only
- Priority: P0
- Scope: Core

### Housing activity overview (TeamActivity)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Timeline of housing events across the roster.
- Entry points: Team dashboard (TeamDashboard)
- Actions and destinations: Team approval (TeamApproval), Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Housing events
- States: Empty
- Permissions: Own team
- Priority: P1
- Scope: Core

### Upcoming arrivals (TeamArrivals)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Athletes moving in soon and anything blocking them.
- Entry points: Team dashboard (TeamDashboard), Upcoming move-in (TeamMoveIn)
- Actions and destinations: Team approval (TeamApproval), Housing assignment details (TeamAssignmentDetail), Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Upcoming move-in (TeamMoveIn), Team settings (TeamSettings)
- Data: Upcoming move-ins
- States: Empty
- Permissions: Own team
- Priority: P1
- Scope: Core

### Upcoming departures (TeamDepartures)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Athletes leaving soon and possible extensions.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Upcoming move-outs
- States: Empty
- Permissions: Own team
- Priority: P1
- Scope: Core

### Active housing assignments (TeamAssignments)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Every athlete with a home and their dates.
- Entry points: Prototype role switcher (DemoHub), Housing activity overview (TeamActivity), Budget allocation per athlete (TeamAllocation), Upcoming arrivals (TeamArrivals), Housing assignment details (TeamAssignmentDetail), Athlete profile and housing status (TeamAthlete), Athlete housing history (TeamAthleteHistory), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Upcoming departures (TeamDepartures), Monthly housing expenses (TeamExpenses), Team invoice history (TeamInvoices), Upcoming move-in (TeamMoveIn), Pending approvals (TeamPending), Housing reassignment (TeamReassign), Relocation alerts (TeamRelocAlerts), Search properties for athletes (TeamSearch), Team settings (TeamSettings), Team staff directory (TeamStaff)
- Actions and destinations: Assign property to athlete (TeamAssign), Housing assignment details (TeamAssignmentDetail), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Search properties for athletes (TeamSearch), Team settings (TeamSettings)
- Data: Assignments
- States: Empty
- Permissions: Own team
- Priority: P0
- Scope: Core

### Pending approvals (TeamPending)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Everything waiting on the team.
- Entry points: Team approval (TeamApproval), Team dashboard (TeamDashboard), Payment approval (TeamPaymentApproval)
- Actions and destinations: Team approval (TeamApproval), Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Payment approval (TeamPaymentApproval), Team settings (TeamSettings)
- Data: Approval requests
- States: Empty (all clear)
- Permissions: Coordinator with approve permission
- Priority: P0
- Scope: Core

### Relocation alerts (TeamRelocAlerts)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Trades, releases and emergencies that need housing action.
- Entry points: Team dashboard (TeamDashboard), Emergency relocation (team) (TeamEmergencyReloc), Trade or release relocation (team) (TeamTradeReloc)
- Actions and destinations: Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Team settings (TeamSettings), Trade or release relocation (team) (TeamTradeReloc)
- Data: Relocation events
- States: Empty
- Permissions: Own team
- Priority: P0
- Scope: Core

### Athlete profile and housing status (TeamAthlete)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: One athlete's profile, verification and current housing.
- Entry points: Housing activity overview (TeamActivity), Athlete housing history (TeamAthleteHistory), Upcoming departures (TeamDepartures), Remove athlete from roster (TeamRemoveAthlete)
- Actions and destinations: Housing assignment details (TeamAssignmentDetail), Active housing assignments (TeamAssignments), Athlete housing history (TeamAthleteHistory), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Remove athlete from roster (TeamRemoveAthlete), Team settings (TeamSettings)
- Data: Athlete (limited fields), assignment
- States: None
- Permissions: Own team; no payments or messages
- Priority: P0
- Scope: Core

### Add or invite athlete (TeamInviteAthlete)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Add an athlete to the team's managed roster.
- Entry points: Team housing (TeamHousing)
- Actions and destinations: Budget allocation per athlete (TeamAllocation), Team housing (TeamHousing), Pending athlete invitation (TeamPendingInvite)
- Data: Invite fields
- States: Validation, duplicate
- Permissions: Coordinator with invite permission
- Priority: P0
- Scope: Core

### Pending athlete invitation (TeamPendingInvite)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Track an invite until the athlete is verified.
- Entry points: Add or invite athlete (TeamInviteAthlete)
- Actions and destinations: Team housing (TeamHousing)
- Data: Invite status
- States: Expired
- Permissions: Own team
- Priority: P1
- Scope: Core

### Remove athlete from roster (TeamRemoveAthlete)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Remove an athlete with a confirmation; bookings stay with the athlete.
- Entry points: Athlete profile and housing status (TeamAthlete)
- Actions and destinations: Athlete profile and housing status (TeamAthlete), Team housing (TeamHousing)
- Data: Roster membership
- States: Confirmation required
- Permissions: Coordinator with roster permission
- Priority: P1
- Scope: Core

### Athlete housing history (TeamAthleteHistory)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Past and current stays for one athlete.
- Entry points: Athlete profile and housing status (TeamAthlete)
- Actions and destinations: Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Past assignments
- States: Empty
- Permissions: Own team
- Priority: P2
- Scope: Core

### Search properties for athletes (TeamSearch)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Search homes with an athlete's needs in mind.
- Entry points: Rejected state (RejectedState), Active housing assignments (TeamAssignments), Recommend property to athlete (TeamRecommend)
- Actions and destinations: Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Recommend property to athlete (TeamRecommend), Team settings (TeamSettings)
- Data: Listings, athlete needs
- States: No results
- Permissions: Coordinator
- Priority: P0
- Scope: Core

### Recommend property to athlete (TeamRecommend)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Recommend, assign or book a home for an athlete.
- Entry points: Assign property to athlete (TeamAssign), Search properties for athletes (TeamSearch)
- Actions and destinations: Assign property to athlete (TeamAssign), Search properties for athletes (TeamSearch)
- Data: Listing, athlete
- States: None
- Permissions: Coordinator with housing permission
- Priority: P0
- Scope: Core

### Assign property to athlete (TeamAssign)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Propose an assignment that needs athlete and team approval.
- Entry points: Active housing assignments (TeamAssignments), Request booking on behalf of athlete (TeamBookOnBehalf), Housing reassignment (TeamReassign), Recommend property to athlete (TeamRecommend)
- Actions and destinations: Request booking on behalf of athlete (TeamBookOnBehalf), Recommend property to athlete (TeamRecommend)
- Data: Assignment draft
- States: None
- Permissions: Coordinator
- Priority: P0
- Scope: Core

### Request booking on behalf of athlete (TeamBookOnBehalf)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Send a booking request for an athlete with dual approval.
- Entry points: Assign property to athlete (TeamAssign)
- Actions and destinations: Team approval (TeamApproval), Assign property to athlete (TeamAssign)
- Data: Booking request
- States: Pending approvals
- Permissions: Coordinator with booking permission
- Priority: P1
- Scope: Core

### Athlete approval (athlete view) (TeamAthleteApproval)

- Status: New in V2
- Role: Athlete
- Purpose: The athlete approves a home the team picked.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Booking confirmed (BookingConfirmed), Home (Home), Search and map (Search)
- Data: Assignment
- States: Approved, declined
- Permissions: The assigned athlete
- Priority: P0
- Scope: Core

### Team approval (TeamApproval)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Team approver signs off on budget before the host gets the request.
- Entry points: Housing activity overview (TeamActivity), Upcoming arrivals (TeamArrivals), Request booking on behalf of athlete (TeamBookOnBehalf), Team dashboard (TeamDashboard), Pending approvals (TeamPending)
- Actions and destinations: Team dashboard (TeamDashboard), Pending approvals (TeamPending)
- Data: Assignment, budget
- States: Confirmation required
- Permissions: Team approver role
- Priority: P0
- Scope: Core

### Housing assignment details (TeamAssignmentDetail)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: One assignment with the same numbers the athlete and host see.
- Entry points: Upcoming arrivals (TeamArrivals), Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Team dashboard (TeamDashboard)
- Actions and destinations: Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Booking finance (central model)
- States: None
- Permissions: Own team; team-paid bookings show amounts
- Priority: P0
- Scope: Core

### Upcoming move-in (TeamMoveIn)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: What's left before an athlete moves in.
- Entry points: Upcoming arrivals (TeamArrivals)
- Actions and destinations: Upcoming arrivals (TeamArrivals), Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Move-in readiness
- States: None
- Permissions: Own team
- Priority: P1
- Scope: Core

### Housing reassignment (TeamReassign)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Move an athlete to a different home.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Assign property to athlete (TeamAssign), Active housing assignments (TeamAssignments)
- Data: Current and candidate homes
- States: None
- Permissions: Coordinator
- Priority: P2
- Scope: Core

### Emergency relocation (team) (TeamEmergencyReloc)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Start an urgent move for an athlete.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Relocation status (RelocationStatus), Relocation alerts (TeamRelocAlerts)
- Data: Athlete, reason, deadline
- States: None
- Permissions: Coordinator
- Priority: P1
- Scope: Core

### Trade or release relocation (team) (TeamTradeReloc)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Close out housing for a traded or released athlete.
- Entry points: Relocation alerts (TeamRelocAlerts)
- Actions and destinations: Traded or released (EarlyExit), Relocation alerts (TeamRelocAlerts)
- Data: Relocation, booking
- States: None
- Permissions: Coordinator
- Priority: P1
- Scope: Core

### Team housing budget (TeamBudget)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Season budget, committed spend and where to drill in.
- Entry points: Prototype role switcher (DemoHub), Housing activity overview (TeamActivity), Budget allocation per athlete (TeamAllocation), Upcoming arrivals (TeamArrivals), Housing assignment details (TeamAssignmentDetail), Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Athlete housing history (TeamAthleteHistory), Consolidated billing (TeamBilling), Team dashboard (TeamDashboard), Upcoming departures (TeamDepartures), Monthly housing expenses (TeamExpenses), Team invoice history (TeamInvoices), Upcoming move-in (TeamMoveIn), Payment approval (TeamPaymentApproval), Pending approvals (TeamPending), Relocation alerts (TeamRelocAlerts), Expense reports (TeamReports), Search properties for athletes (TeamSearch), Team settings (TeamSettings), Team staff directory (TeamStaff)
- Actions and destinations: Budget allocation per athlete (TeamAllocation), Active housing assignments (TeamAssignments), Consolidated billing (TeamBilling), Team dashboard (TeamDashboard), Monthly housing expenses (TeamExpenses), Team housing (TeamHousing), Expense reports (TeamReports), Team settings (TeamSettings)
- Data: Budget, commitments
- States: None
- Permissions: Coordinator with finance permission
- Priority: P0
- Scope: Core

### Budget allocation per athlete (TeamAllocation)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: How much each athlete may spend and is spending.
- Entry points: Team housing budget (TeamBudget), Add or invite athlete (TeamInviteAthlete)
- Actions and destinations: Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Allocations
- States: None
- Permissions: Finance permission
- Priority: P1
- Scope: Core

### Monthly housing expenses (TeamExpenses)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Team-paid housing cost by month.
- Entry points: Team housing budget (TeamBudget), Expense details (TeamExpenseDetail)
- Actions and destinations: Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Expense details (TeamExpenseDetail), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Team charges by month
- States: None
- Permissions: Finance permission
- Priority: P1
- Scope: Core

### Consolidated billing (TeamBilling)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: One bill for all team-paid housing in a month.
- Entry points: Team housing budget (TeamBudget), Team invoice history (TeamInvoices), Team settings (TeamSettings)
- Actions and destinations: Team housing budget (TeamBudget), Team invoice history (TeamInvoices), Payment approval (TeamPaymentApproval)
- Data: Team charges
- States: Paid, overdue
- Permissions: Finance permission
- Priority: P1
- Scope: Core

### Team invoice history (TeamInvoices)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Past consolidated bills.
- Entry points: Consolidated billing (TeamBilling)
- Actions and destinations: Active housing assignments (TeamAssignments), Consolidated billing (TeamBilling), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Expense details (TeamExpenseDetail), Team housing (TeamHousing), Team settings (TeamSettings)
- Data: Team invoices
- States: Empty
- Permissions: Finance permission
- Priority: P2
- Scope: Core

### Expense details (TeamExpenseDetail)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Breakdown of one team-paid booking.
- Entry points: Monthly housing expenses (TeamExpenses), Team invoice history (TeamInvoices)
- Actions and destinations: Monthly housing expenses (TeamExpenses)
- Data: Booking finance
- States: None
- Permissions: Finance permission
- Priority: P2
- Scope: Core

### Payment approval (TeamPaymentApproval)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Finance approves a consolidated bill.
- Entry points: Consolidated billing (TeamBilling), Pending approvals (TeamPending)
- Actions and destinations: Team housing budget (TeamBudget), Pending approvals (TeamPending)
- Data: Bill
- States: Confirmation required
- Permissions: Team approver with finance permission
- Priority: P1
- Scope: Core

### Expense reports (TeamReports)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Spending reports for team finance.
- Entry points: Team housing budget (TeamBudget), Report export (TeamReportExport)
- Actions and destinations: Team housing budget (TeamBudget), Report export (TeamReportExport)
- Data: Aggregated charges
- States: None
- Permissions: Finance permission
- Priority: P2
- Scope: Core

### Report export (TeamReportExport)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Download a report in a chosen format.
- Entry points: Expense reports (TeamReports)
- Actions and destinations: Expense reports (TeamReports)
- Data: Report parameters
- States: Generating, ready, failed
- Permissions: Finance permission
- Priority: P2
- Scope: Core

### Team staff directory (TeamStaff)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Who on the team can use the portal.
- Entry points: Invite team staff (TeamInviteStaff), Staff permissions (TeamPermissions), Team settings (TeamSettings)
- Actions and destinations: Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Invite team staff (TeamInviteStaff), Staff permissions (TeamPermissions), Team settings (TeamSettings)
- Data: Staff members and roles
- States: None
- Permissions: Team owner
- Priority: P1
- Scope: Core

### Invite team staff (TeamInviteStaff)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Invite a staff member with a role.
- Entry points: Team staff directory (TeamStaff)
- Actions and destinations: Team staff directory (TeamStaff)
- Data: Invite fields
- States: Validation
- Permissions: Team owner
- Priority: P1
- Scope: Core

### Staff roles (TeamRoles)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: What each team role can do.
- Entry points: Team settings (TeamSettings)
- Actions and destinations: Staff permissions (TeamPermissions), Team settings (TeamSettings)
- Data: Role definitions
- States: None
- Permissions: Team owner
- Priority: P1
- Scope: Core

### Staff permissions (TeamPermissions)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Fine-tune what one staff member can do.
- Entry points: Staff roles (TeamRoles), Team staff directory (TeamStaff)
- Actions and destinations: Team staff directory (TeamStaff)
- Data: Permissions
- States: Saved
- Permissions: Team owner
- Priority: P1
- Scope: Core

### Team settings (TeamSettings)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Team profile, season and portal settings.
- Entry points: Housing activity overview (TeamActivity), Team activity history (TeamActivityLog), Budget allocation per athlete (TeamAllocation), Upcoming arrivals (TeamArrivals), Housing assignment details (TeamAssignmentDetail), Active housing assignments (TeamAssignments), Athlete profile and housing status (TeamAthlete), Athlete housing history (TeamAthleteHistory), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Upcoming departures (TeamDepartures), Monthly housing expenses (TeamExpenses), Team invoice history (TeamInvoices), Upcoming move-in (TeamMoveIn), Pending approvals (TeamPending), Relocation alerts (TeamRelocAlerts), Staff roles (TeamRoles), Search properties for athletes (TeamSearch), Team staff directory (TeamStaff)
- Actions and destinations: Team activity history (TeamActivityLog), Active housing assignments (TeamAssignments), Consolidated billing (TeamBilling), Team housing budget (TeamBudget), Team dashboard (TeamDashboard), Team housing (TeamHousing), Staff roles (TeamRoles), Team staff directory (TeamStaff)
- Data: Team settings
- States: None
- Permissions: Team owner
- Priority: P1
- Scope: Core

### Team activity history (TeamActivityLog)

- Status: New in V2
- Role: Team housing coordinator
- Purpose: Who on staff did what, and when.
- Entry points: Team settings (TeamSettings)
- Actions and destinations: Team settings (TeamSettings)
- Data: Team audit events
- States: None
- Permissions: Team owner
- Priority: P2
- Scope: Core


## Administration

### Admin activity log (AdminAudit)

- Status: Original V1 (V1 ref 65)
- Role: Administrator
- Purpose: Activity log.
- Entry points: Admin dashboard (AdminDashboard), Admin more menu (AdminMore)
- Actions and destinations: Admin dashboard (AdminDashboard)
- Data: Audit events
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core

### Admin: review damage claim (AdminClaim)

- Status: Original V1 (V1 ref 67)
- Role: Administrator
- Purpose: Review a damage claim.
- Entry points: Damage claim management (AdminClaims), Admin dashboard (AdminDashboard)
- Actions and destinations: Admin dashboard (AdminDashboard)
- Data: Claim
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core

### Admin dashboard (AdminDashboard)

- Status: Improved in V2 (V1 ref 64)
- Role: Administrator
- Purpose: Admin overview.
- Entry points: Athlete verification queue (AdminAthleteQueue), Athlete management (AdminAthletes), Admin activity log (AdminAudit), Booking management (AdminBookings), Admin: review damage claim (AdminClaim), Damage claim management (AdminClaims), Admin: decline with reason (AdminDecline), Dispute management (AdminDisputes), Host verification queue (AdminHostQueue), Host management (AdminHosts), Admin more menu (AdminMore), Property approval queue (AdminPropertyQueue), Review queues (AdminQueues), Team organization management (AdminTeams), Support ticket management (AdminTickets), Transaction management (AdminTransactions), User directory (AdminUsers), Prototype role switcher (DemoHub)
- Actions and destinations: Admin activity log (AdminAudit), Admin: review damage claim (AdminClaim), Admin: decline with reason (AdminDecline), Admin: review listing (AdminListing), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User directory (AdminUsers), Admin: verify member (AdminVerify)
- Data: Counts
- States: None
- Permissions: Admin
- Priority: P0
- Scope: Core
- V2 changes: Admin tab bar added (Users, Queues, Money, More)

### Admin: decline with reason (AdminDecline)

- Status: Original V1 (V1 ref 66)
- Role: Administrator
- Purpose: Decline with reason.
- Entry points: Admin dashboard (AdminDashboard), Admin: verify member (AdminVerify)
- Actions and destinations: Admin dashboard (AdminDashboard), Admin: verify member (AdminVerify)
- Data: None
- States: None
- Permissions: Admin
- Priority: P0
- Scope: Core

### Admin: review listing (AdminListing)

- Status: Original V1 (V1 ref 24)
- Role: Administrator
- Purpose: Review a listing.
- Entry points: Admin dashboard (AdminDashboard), Property approval queue (AdminPropertyQueue), Property rejection (AdminPropertyReject), Admin: verify member (AdminVerify)
- Actions and destinations: Admin: verify member (AdminVerify)
- Data: Listing
- States: None
- Permissions: Admin
- Priority: P0
- Scope: Core

### Admin: verify member (AdminVerify)

- Status: Original V1 (V1 ref 23)
- Role: Administrator
- Purpose: Verify a member.
- Entry points: Athlete verification queue (AdminAthleteQueue), Athlete management (AdminAthletes), Admin dashboard (AdminDashboard), Admin: decline with reason (AdminDecline), Host verification queue (AdminHostQueue), Admin: review listing (AdminListing), User directory (AdminUsers)
- Actions and destinations: Admin: decline with reason (AdminDecline), Admin: review listing (AdminListing)
- Data: Verification
- States: None
- Permissions: Admin
- Priority: P0
- Scope: Core

### User directory (AdminUsers)

- Status: New in V2
- Role: Administrator
- Purpose: Find any user by name, email or ID and filter by type.
- Entry points: Athlete verification queue (AdminAthleteQueue), Athlete management (AdminAthletes), Booking management (AdminBookings), Damage claim management (AdminClaims), Admin dashboard (AdminDashboard), Dispute management (AdminDisputes), Host verification queue (AdminHostQueue), Host management (AdminHosts), Admin more menu (AdminMore), Property approval queue (AdminPropertyQueue), Review queues (AdminQueues), Account reinstatement (AdminReinstate), Restricted administrator view (AdminRestricted), Team organization management (AdminTeams), Support ticket management (AdminTickets), Transaction management (AdminTransactions), User details (AdminUserDetail)
- Actions and destinations: Athlete management (AdminAthletes), Admin dashboard (AdminDashboard), Host management (AdminHosts), Admin more menu (AdminMore), Review queues (AdminQueues), Account reinstatement (AdminReinstate), Team organization management (AdminTeams), Transaction management (AdminTransactions), User details (AdminUserDetail), Admin: verify member (AdminVerify)
- Data: Users (paged, searchable)
- States: Empty search, loading, error
- Permissions: Admin; restricted admins see masked contact info
- Priority: P0
- Scope: Core

### Athlete management (AdminAthletes)

- Status: New in V2
- Role: Administrator
- Purpose: Athlete accounts with verification and standing.
- Entry points: User directory (AdminUsers)
- Actions and destinations: Athlete verification queue (AdminAthleteQueue), Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Account reinstatement (AdminReinstate), Transaction management (AdminTransactions), User details (AdminUserDetail), User directory (AdminUsers), Admin: verify member (AdminVerify)
- Data: Athletes
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core

### Host management (AdminHosts)

- Status: New in V2
- Role: Administrator
- Purpose: Host accounts, properties and payout health.
- Entry points: User directory (AdminUsers)
- Actions and destinations: Admin dashboard (AdminDashboard), Host verification queue (AdminHostQueue), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User details (AdminUserDetail), User directory (AdminUsers)
- Data: Hosts
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core

### Team organization management (AdminTeams)

- Status: New in V2
- Role: Administrator
- Purpose: Team organizations, staff and pilot status.
- Entry points: User directory (AdminUsers)
- Actions and destinations: Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: Teams
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core

### User details (AdminUserDetail)

- Status: New in V2
- Role: Administrator
- Purpose: One user's account, standing and actions.
- Entry points: Athlete management (AdminAthletes), Host management (AdminHosts), Security alerts (AdminSecurityAlerts), Account suspension (AdminSuspend), User directory (AdminUsers)
- Actions and destinations: Booking details (admin) (AdminBookingDetail), Request additional documentation (AdminRequestDocs), Account suspension (AdminSuspend), User directory (AdminUsers)
- Data: User record (masked by default)
- States: None
- Permissions: Admin; reveal requires reason and is logged
- Priority: P0
- Scope: Core

### Account suspension (AdminSuspend)

- Status: New in V2
- Role: Administrator
- Purpose: Suspend a user with reason, message and confirmation.
- Entry points: User details (AdminUserDetail)
- Actions and destinations: User details (AdminUserDetail)
- Data: Suspension reason
- States: Confirmation required
- Permissions: Full admin only
- Priority: P0
- Scope: Core

### Account reinstatement (AdminReinstate)

- Status: New in V2
- Role: Administrator
- Purpose: Lift a suspension with a note and confirmation.
- Entry points: Athlete management (AdminAthletes), User directory (AdminUsers)
- Actions and destinations: Verification appeal (admin) (AdminAppeal), User directory (AdminUsers)
- Data: Suspension, appeal
- States: Confirmation required
- Permissions: Full admin only
- Priority: P1
- Scope: Core

### Review queues (AdminQueues)

- Status: New in V2
- Role: Administrator
- Purpose: Every queue with counts, oldest first.
- Entry points: Verification appeal (admin) (AdminAppeal), Athlete verification queue (AdminAthleteQueue), Athlete management (AdminAthletes), Booking management (AdminBookings), Damage claim management (AdminClaims), Admin dashboard (AdminDashboard), Dispute management (AdminDisputes), Host verification queue (AdminHostQueue), Host management (AdminHosts), Admin more menu (AdminMore), Property approval queue (AdminPropertyQueue), Team organization management (AdminTeams), Support ticket management (AdminTickets), Transaction management (AdminTransactions), User directory (AdminUsers), Prototype role switcher (DemoHub)
- Actions and destinations: Verification appeal (admin) (AdminAppeal), Athlete verification queue (AdminAthleteQueue), Damage claim management (AdminClaims), Admin dashboard (AdminDashboard), Dispute management (AdminDisputes), Host verification queue (AdminHostQueue), Admin more menu (AdminMore), Property approval queue (AdminPropertyQueue), Support ticket management (AdminTickets), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: Queue counts
- States: None
- Permissions: Admin; restricted admins see assigned queues
- Priority: P0
- Scope: Core

### Athlete verification queue (AdminAthleteQueue)

- Status: New in V2
- Role: Administrator
- Purpose: Athletes waiting for verification, oldest first.
- Entry points: Athlete management (AdminAthletes), Review queues (AdminQueues), Request additional documentation (AdminRequestDocs)
- Actions and destinations: Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Request additional documentation (AdminRequestDocs), Transaction management (AdminTransactions), User directory (AdminUsers), Admin: verify member (AdminVerify)
- Data: Verification requests
- States: Empty
- Permissions: Admin with verification permission
- Priority: P0
- Scope: Core

### Host verification queue (AdminHostQueue)

- Status: New in V2
- Role: Administrator
- Purpose: Hosts waiting for identity and ownership checks.
- Entry points: Host management (AdminHosts), Review queues (AdminQueues)
- Actions and destinations: Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User directory (AdminUsers), Admin: verify member (AdminVerify)
- Data: Host verification requests
- States: Empty
- Permissions: Admin with verification permission
- Priority: P0
- Scope: Core

### Request additional documentation (AdminRequestDocs)

- Status: New in V2
- Role: Administrator
- Purpose: Ask a member for a specific document with a deadline.
- Entry points: Athlete verification queue (AdminAthleteQueue), User details (AdminUserDetail)
- Actions and destinations: Athlete verification queue (AdminAthleteQueue)
- Data: Request reason
- States: None
- Permissions: Admin with verification permission
- Priority: P0
- Scope: Core

### Verification appeal (admin) (AdminAppeal)

- Status: New in V2
- Role: Administrator
- Purpose: Decide a member's appeal with a required note.
- Entry points: Review queues (AdminQueues), Account reinstatement (AdminReinstate)
- Actions and destinations: Review queues (AdminQueues)
- Data: Appeal, original decision
- States: None
- Permissions: Admin not involved in the original decision
- Priority: P1
- Scope: Core

### Property approval queue (AdminPropertyQueue)

- Status: New in V2
- Role: Administrator
- Purpose: Listings waiting for approval.
- Entry points: Property rejection (AdminPropertyReject), Review queues (AdminQueues)
- Actions and destinations: Admin dashboard (AdminDashboard), Admin: review listing (AdminListing), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: Listing reviews
- States: Empty
- Permissions: Admin with listing permission
- Priority: P0
- Scope: Core

### Property rejection (AdminPropertyReject)

- Status: New in V2
- Role: Administrator
- Purpose: Reject a listing with reason and confirmation.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Admin: review listing (AdminListing), Property approval queue (AdminPropertyQueue)
- Data: Rejection reason
- States: Confirmation required
- Permissions: Full admin
- Priority: P1
- Scope: Core

### Booking management (AdminBookings)

- Status: New in V2
- Role: Administrator
- Purpose: All bookings, searchable.
- Entry points: Booking details (admin) (AdminBookingDetail), Admin more menu (AdminMore)
- Actions and destinations: Booking details (admin) (AdminBookingDetail), Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: Bookings
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core

### Booking details (admin) (AdminBookingDetail)

- Status: New in V2
- Role: Administrator
- Purpose: Admin view of a booking with the same numbers as athlete and host.
- Entry points: Booking management (AdminBookings), User details (AdminUserDetail)
- Actions and destinations: Booking management (AdminBookings)
- Data: Booking finance (central model)
- States: None
- Permissions: Admin
- Priority: P0
- Scope: Core

### Transaction management (AdminTransactions)

- Status: New in V2
- Role: Administrator
- Purpose: Charges, payouts and refunds across the platform.
- Entry points: Athlete verification queue (AdminAthleteQueue), Athlete management (AdminAthletes), Booking management (AdminBookings), Damage claim management (AdminClaims), Admin dashboard (AdminDashboard), Dispute management (AdminDisputes), Host verification queue (AdminHostQueue), Host management (AdminHosts), Admin more menu (AdminMore), Property approval queue (AdminPropertyQueue), Review queues (AdminQueues), Refund approval (AdminRefundApproval), Team organization management (AdminTeams), Support ticket management (AdminTickets), Transaction details (admin) (AdminTransactionDetail), User directory (AdminUsers)
- Actions and destinations: Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Refund approval (AdminRefundApproval), Transaction details (admin) (AdminTransactionDetail), User directory (AdminUsers)
- Data: Ledger
- States: None
- Permissions: Admin with finance permission
- Priority: P0
- Scope: Core

### Transaction details (admin) (AdminTransactionDetail)

- Status: New in V2
- Role: Administrator
- Purpose: One charge split into rent, fees, deposit and payout.
- Entry points: Transaction management (AdminTransactions)
- Actions and destinations: Transaction management (AdminTransactions)
- Data: Transaction
- States: None
- Permissions: Finance permission
- Priority: P1
- Scope: Core

### Refund approval (AdminRefundApproval)

- Status: New in V2
- Role: Administrator
- Purpose: Approve or decline a refund with confirmation.
- Entry points: Transaction management (AdminTransactions)
- Actions and destinations: Transaction management (AdminTransactions)
- Data: Refund request
- States: Confirmation required
- Permissions: Finance permission; above limit needs second approver
- Priority: P0
- Scope: Core

### Dispute management (AdminDisputes)

- Status: New in V2
- Role: Administrator
- Purpose: Open disputes between members.
- Entry points: Dispute details (AdminDisputeDetail), Review queues (AdminQueues)
- Actions and destinations: Admin dashboard (AdminDashboard), Dispute details (AdminDisputeDetail), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: Disputes
- States: Empty
- Permissions: Admin
- Priority: P1
- Scope: Core

### Dispute details (AdminDisputeDetail)

- Status: New in V2
- Role: Administrator
- Purpose: Compare evidence and decide a dispute.
- Entry points: Dispute management (AdminDisputes)
- Actions and destinations: Dispute management (AdminDisputes)
- Data: Dispute evidence
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core

### Damage claim management (AdminClaims)

- Status: New in V2
- Role: Administrator
- Purpose: Damage claims against deposits.
- Entry points: Review queues (AdminQueues)
- Actions and destinations: Admin: review damage claim (AdminClaim), Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: Claims
- States: Empty
- Permissions: Admin
- Priority: P1
- Scope: Core

### Support ticket management (AdminTickets)

- Status: New in V2
- Role: Administrator
- Purpose: Support queue with urgent first.
- Entry points: Review queues (AdminQueues), Restricted administrator view (AdminRestricted), Support ticket assignment (AdminTicketAssign)
- Actions and destinations: Admin dashboard (AdminDashboard), Admin more menu (AdminMore), Review queues (AdminQueues), Support ticket assignment (AdminTicketAssign), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: Tickets
- States: Empty
- Permissions: Support role
- Priority: P0
- Scope: Core

### Support ticket assignment (AdminTicketAssign)

- Status: New in V2
- Role: Administrator
- Purpose: Assign and prioritize a ticket.
- Entry points: Support ticket management (AdminTickets)
- Actions and destinations: Support ticket management (AdminTickets)
- Data: Ticket, staff
- States: None
- Permissions: Support lead
- Priority: P1
- Scope: Core

### Administrator directory (AdminDirectory)

- Status: New in V2
- Role: Administrator
- Purpose: Who has admin access and at what level.
- Entry points: Invite administrator (AdminInvite), Admin more menu (AdminMore), Restricted administrator view (AdminRestricted), Administrator role management (AdminRoles)
- Actions and destinations: Invite administrator (AdminInvite), Admin more menu (AdminMore), Restricted administrator view (AdminRestricted), Administrator role management (AdminRoles)
- Data: Admin users
- States: None
- Permissions: Owner
- Priority: P1
- Scope: Core

### Invite administrator (AdminInvite)

- Status: New in V2
- Role: Administrator
- Purpose: Invite a staff member to the admin app.
- Entry points: Administrator directory (AdminDirectory)
- Actions and destinations: Administrator directory (AdminDirectory)
- Data: Invite
- States: None
- Permissions: Owner
- Priority: P1
- Scope: Core

### Administrator role management (AdminRoles)

- Status: New in V2
- Role: Administrator
- Purpose: What each admin role can do.
- Entry points: Administrator directory (AdminDirectory)
- Actions and destinations: Administrator directory (AdminDirectory)
- Data: Role matrix
- States: None
- Permissions: Owner
- Priority: P1
- Scope: Core

### Restricted administrator view (AdminRestricted)

- Status: New in V2
- Role: Restricted administrator
- Purpose: Shows exactly what a restricted admin can and can't do.
- Entry points: Administrator directory (AdminDirectory), Admin more menu (AdminMore), Prototype role switcher (DemoHub)
- Actions and destinations: Administrator directory (AdminDirectory), Support ticket management (AdminTickets), User directory (AdminUsers)
- Data: Permissions
- States: Unauthorized when deep-linking into locked areas
- Permissions: Restricted admin
- Priority: P1
- Scope: Core

### Security alerts (AdminSecurityAlerts)

- Status: New in V2
- Role: Administrator
- Purpose: Suspicious sign ins and blocked access attempts.
- Entry points: Admin more menu (AdminMore)
- Actions and destinations: Admin more menu (AdminMore), User details (AdminUserDetail)
- Data: Security events
- States: Empty
- Permissions: Full admin
- Priority: P0
- Scope: Core

### Admin more menu (AdminMore)

- Status: New in V2
- Role: Administrator
- Purpose: Secondary admin areas.
- Entry points: Athlete verification queue (AdminAthleteQueue), Athlete management (AdminAthletes), Booking management (AdminBookings), Damage claim management (AdminClaims), Admin dashboard (AdminDashboard), Administrator directory (AdminDirectory), Dispute management (AdminDisputes), Host verification queue (AdminHostQueue), Host management (AdminHosts), Property approval queue (AdminPropertyQueue), Review queues (AdminQueues), Security alerts (AdminSecurityAlerts), Team organization management (AdminTeams), Support ticket management (AdminTickets), Transaction management (AdminTransactions), User directory (AdminUsers)
- Actions and destinations: Admin activity log (AdminAudit), Booking management (AdminBookings), Admin dashboard (AdminDashboard), Administrator directory (AdminDirectory), Review queues (AdminQueues), Restricted administrator view (AdminRestricted), Security alerts (AdminSecurityAlerts), Transaction management (AdminTransactions), User directory (AdminUsers)
- Data: None
- States: None
- Permissions: Admin
- Priority: P1
- Scope: Core


## Notifications and support

### Contact us (Contact)

- Status: Improved in V2 (V1 ref 29)
- Role: All roles
- Purpose: Contact ProKribs.
- Entry points: Already registered (DuplicateAccount), Something went wrong (ErrorScreen), FAQ (FAQ), Account (Profile), Too many attempts (SignInLocked), Strike notice (StrikeNotice)
- Actions and destinations: Messages (Inbox), Account (Profile)
- Data: Message
- States: None
- Permissions: Any
- Priority: P1
- Scope: Core
- V2 changes: Removed invented 24/7 claim; contact details shown as pending

### FAQ (FAQ)

- Status: Improved in V2 (V1 ref 28)
- Role: All roles
- Purpose: Frequently asked questions.
- Entry points: Account (Profile)
- Actions and destinations: Contact us (Contact), Account (Profile)
- Data: None
- States: None
- Permissions: Any
- Priority: P1
- Scope: Core
- V2 changes: Removed bracket placeholders

### Messages (Inbox)

- Status: Original V1 (V1 ref 15)
- Role: All roles
- Purpose: Message thread with contact info hidden.
- Entry points: Contact us (Contact), Conversations (Conversations), Appointment scheduling (MaintAppointment), Maintenance request details (MaintDetail), Booking request details (RequestDetails), Request sent (Requested), Help (Support), Report an urgent issue (UrgentIssue)
- Actions and destinations: Trip (Trip)
- Data: Messages
- States: None
- Permissions: Participants
- Priority: P0
- Scope: Core

### Notifications (Notifications)

- Status: Improved in V2 (V1 ref 26)
- Role: All roles
- Purpose: Recent alerts and quick settings.
- Entry points: Home (Home), No homes found (NoResults), Account (Profile)
- Actions and destinations: Notification center (NotificationCenter), Notification preferences (NotificationPrefs), Account (Profile), Request sent (Requested), Saved homes (Saved), Under review (UnderReview)
- Data: None
- States: None
- Permissions: Own account
- Priority: P1
- Scope: Core
- V2 changes: Links to the new notification center and preferences

### Turn on notifications (PushPermission)

- Status: Original V1 (V1 ref 70)
- Role: All roles
- Purpose: Ask to turn on notifications.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Request sent (Requested)
- Data: None
- States: None
- Permissions: Any
- Priority: P1
- Scope: Core

### Help (Support)

- Status: Improved in V2 (V1 ref 16)
- Role: All roles
- Purpose: Help hub.
- Entry points: Traded or released (EarlyExit), House rules and strikes (HouseRules), Move-in checklist (MoveIn), Payment didn't go through (PaymentFailed), Account secured (SecureAccount), Support history (SupportHistory), New support request (SupportNew), Trip (Trip), Report an urgent issue (UrgentIssue)
- Actions and destinations: Traded or released (EarlyExit), House rules and strikes (HouseRules), Messages (Inbox), Payment schedule (Payments), Trip (Trip), Report an urgent issue (UrgentIssue)
- Data: None
- States: None
- Permissions: Any
- Priority: P0
- Scope: Core
- V2 changes: Removed invented 24/7 availability

### Conversations (Conversations)

- Status: New in V2
- Role: All roles
- Purpose: Every conversation with hosts, support and team staff, searchable.
- Entry points: Active stay (ActiveStay), Attachment preview (AttachmentPreview), Block user (BlockUser), Current tenants (CurrentTenants), Document center (DocumentCenter), Earnings transaction history (EarningsHistory), Empty state (EmptyState), Financial overview (FinOverview), Home (Home), Host earnings overview (HostEarnings), Host today (HostHome), Host maintenance inbox (HostMaintInbox), Property performance overview (HostPerformance), Upcoming reservations (HostReservations), Host review management (HostReviews), Tenant details (host) (HostTenant), Invoice history (Invoices), Listing approval status (ListingApprovalStatus), Loading state (LoadingState), Maintenance dashboard (MaintDashboard), Maintenance request details (MaintDetail), Maintenance history (MaintHistory), Messaging mode (decision preview) (MessagingPolicy), My trips (MyTrips), Notification center (NotificationCenter), Payment methods (PaymentMethods), Payout details (PayoutDetail), Payouts (Payouts), Property portfolio (Portfolio), Privacy preferences (PrivacyPrefs), Account (Profile), Individual property dashboard (PropertyDashboard), Recently viewed (RecentlyViewed), Refund status (RefundStatus), Rejected state (RejectedState), Relocation dashboard (RelocationDashboard), Report received (ReportSent), Report user (ReportUser), Saved searches (SavedSearches), Search and map (Search), Signed agreements (SignedAgreements), Transaction history (Transactions), Trip (Trip), Upcoming departures (UpcomingDepartures), Upcoming payments (UpcomingPayments)
- Actions and destinations: Attachment preview (AttachmentPreview), Home (Home), Messages (Inbox), My trips (MyTrips), Notification center (NotificationCenter), Account (Profile), Search and map (Search), Support ticket (SupportTicket)
- Data: Threads with last message and unread state
- States: Empty, no results, loading, offline
- Permissions: Participants only
- Priority: P0
- Scope: Core

### Notification center (NotificationCenter)

- Status: New in V2
- Role: All roles
- Purpose: All alerts grouped into categories, each linking to the screen it is about.
- Entry points: Conversations (Conversations), Notification detail (NotificationDetail), Notifications (Notifications)
- Actions and destinations: Check-in details unlocked (CheckInDetails), Conversations (Conversations), Home (Home), Lease agreement overview (LeaseOverview), My trips (MyTrips), New sign in alert (NewSignInAlert), Notification detail (NotificationDetail), Notification preferences (NotificationPrefs), Payment required (PaymentRequired), Account (Profile), Receipt details and share (ReceiptDetail), Search and map (Search), Upcoming payments (UpcomingPayments)
- Data: Notifications with category and target
- States: Empty per tab
- Permissions: Own notifications
- Priority: P0
- Scope: Core

### Notification detail (NotificationDetail)

- Status: New in V2
- Role: All roles
- Purpose: Full text of a notification that needs more than one line.
- Entry points: Notification center (NotificationCenter)
- Actions and destinations: Notification center (NotificationCenter), Updated terms (PolicyUpdate)
- Data: Notification body
- States: None
- Permissions: Recipient
- Priority: P2
- Scope: Core

### Notification preferences (NotificationPrefs)

- Status: New in V2
- Role: All roles
- Purpose: Channel choices per alert type, with security and payments locked on.
- Entry points: Notification center (NotificationCenter), Notifications (Notifications)
- Actions and destinations: Account (Profile)
- Data: Notification settings
- States: Push permission off
- Permissions: Own account
- Priority: P1
- Scope: Core

### Attachment preview (AttachmentPreview)

- Status: New in V2
- Role: All roles
- Purpose: View a photo or file sent in a chat.
- Entry points: Conversations (Conversations)
- Actions and destinations: Conversations (Conversations), Report user (ReportUser)
- Data: Attachment file
- States: Loading, blocked file type, scan failed
- Permissions: Thread participants
- Priority: P2
- Scope: Core

### New support request (SupportNew)

- Status: New in V2
- Role: All roles
- Purpose: Open a support ticket tied to a booking.
- Entry points: Account suspended (AccountSuspended), Disputed booking (DisputedBooking), Expired state (ExpiredState), Payout failure (PayoutFailure), Refund status (RefundStatus), Emergency relocation request (RelocEmergency), Relocation status (RelocationStatus), Support history (SupportHistory), Transaction details (TransactionDetail)
- Actions and destinations: Help (Support), Support ticket (SupportTicket)
- Data: Ticket topic, booking, message, photos
- States: Sending, failed
- Permissions: Signed in users
- Priority: P0
- Scope: Core

### Support history (SupportHistory)

- Status: New in V2
- Role: All roles
- Purpose: Past and open support requests.
- Entry points: Escalation (Escalation), Support ticket (SupportTicket)
- Actions and destinations: Help (Support), New support request (SupportNew), Support ticket (SupportTicket)
- Data: Tickets
- States: Empty
- Permissions: Own tickets
- Priority: P1
- Scope: Core

### Support ticket (SupportTicket)

- Status: New in V2
- Role: All roles
- Purpose: One ticket with its history and replies.
- Entry points: Conversations (Conversations), Escalation (Escalation), Support history (SupportHistory), New support request (SupportNew)
- Actions and destinations: Escalation (Escalation), Support history (SupportHistory)
- Data: Ticket thread
- States: Open, waiting on you, resolved, reopened
- Permissions: Ticket owner and support staff
- Priority: P1
- Scope: Core

### Escalation (Escalation)

- Status: New in V2
- Role: All roles
- Purpose: Raise a ticket to a senior reviewer.
- Entry points: Support ticket (SupportTicket)
- Actions and destinations: Support history (SupportHistory), Support ticket (SupportTicket)
- Data: Escalation reason
- States: None
- Permissions: Ticket owner
- Priority: P2
- Scope: Core

### Messaging mode (decision preview) (MessagingPolicy)

- Status: New in V2
- Role: Product team
- Purpose: Shows both messaging policies so the team can choose.
- Entry points: Prototype role switcher (DemoHub)
- Actions and destinations: Conversations (Conversations)
- Data: None
- States: None
- Permissions: Internal preview
- Priority: P1
- Scope: Decision


## Privacy, trust and account

### Delete account (DeleteAccount)

- Status: Original V1 (V1 ref 69)
- Role: All roles
- Purpose: Delete the account.
- Entry points: Security and privacy (Security)
- Actions and destinations: Security and privacy (Security)
- Data: None
- States: Confirmation
- Permissions: Own account
- Priority: P1
- Scope: Core

### Signed in devices (Devices)

- Status: Original V1 (V1 ref 33)
- Role: All roles
- Purpose: Signed in devices.
- Entry points: Security and privacy (Security)
- Actions and destinations: Reset password (ForgotPassword), Security and privacy (Security)
- Data: Devices
- States: None
- Permissions: Own account
- Priority: P1
- Scope: Core

### House rules and strikes (HouseRules)

- Status: Original V1 (V1 ref 57)
- Role: All roles
- Purpose: House rules and the two strike policy.
- Entry points: Active stay (ActiveStay), Listing rules (ListingRules), Strike notice (StrikeNotice), Help (Support)
- Actions and destinations: Help (Support), Trip (Trip)
- Data: None
- States: None
- Permissions: Any
- Priority: P0
- Scope: Core

### Terms of Service (LegalDoc)

- Status: Improved in V2 (V1 ref 68)
- Role: All roles
- Purpose: Terms of Service reader.
- Entry points: Host agreements (HostAgreements), Updated terms (PolicyUpdate), Account (Profile), Signed agreements (SignedAgreements)
- Actions and destinations: Terms and agreements (Agreements)
- Data: None
- States: None
- Permissions: Any
- Priority: P1
- Scope: Core
- V2 changes: Pending date; no invented legal text or address

### New sign in alert (NewSignInAlert)

- Status: Original V1 (V1 ref 34)
- Role: All roles
- Purpose: Alert for a new sign in.
- Entry points: Notification center (NotificationCenter)
- Actions and destinations: Home (Home), Account secured (SecureAccount)
- Data: None
- States: None
- Permissions: Own account
- Priority: P0
- Scope: Core

### Updated terms (PolicyUpdate)

- Status: Original V1 (V1 ref 41)
- Role: All roles
- Purpose: Accept updated terms.
- Entry points: Notification detail (NotificationDetail)
- Actions and destinations: Home (Home), Terms of Service (LegalDoc)
- Data: None
- States: None
- Permissions: Any
- Priority: P1
- Scope: Core

### Account secured (SecureAccount)

- Status: Original V1 (V1 ref 34b)
- Role: All roles
- Purpose: Account secured after an alert.
- Entry points: New sign in alert (NewSignInAlert), Recovery identity check (RecoveryVerify), Security activity history (SecurityActivity)
- Actions and destinations: Reset password (ForgotPassword), Home (Home), Help (Support)
- Data: None
- States: Success
- Permissions: Own account
- Priority: P1
- Scope: Core

### Security and privacy (Security)

- Status: Original V1 (V1 ref 25)
- Role: All roles
- Purpose: Security and privacy settings.
- Entry points: Delete account (DeleteAccount), Signed in devices (Devices), Account (Profile), Security activity history (SecurityActivity)
- Actions and destinations: Terms and agreements (Agreements), Delete account (DeleteAccount), Signed in devices (Devices), Reset password (ForgotPassword), Welcome (Main), Account (Profile)
- Data: None
- States: None
- Permissions: Own account
- Priority: P0
- Scope: Core

### Strike notice (StrikeNotice)

- Status: Original V1 (V1 ref 56)
- Role: Athlete
- Purpose: A strike was recorded.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Contact us (Contact), House rules and strikes (HouseRules), Trip (Trip)
- Data: Strike
- States: None
- Permissions: Athlete
- Priority: P1
- Scope: Core

### Report user (ReportUser)

- Status: New in V2
- Role: All roles
- Purpose: Report a member for unsafe or off-platform behavior.
- Entry points: Attachment preview (AttachmentPreview), Tenant details (host) (HostTenant)
- Actions and destinations: Conversations (Conversations), Report received (ReportSent)
- Data: Report reason, details
- States: None
- Permissions: Signed in
- Priority: P0
- Scope: Core

### Report received (ReportSent)

- Status: New in V2
- Role: All roles
- Purpose: Confirmation after a report.
- Entry points: Report user (ReportUser)
- Actions and destinations: Conversations (Conversations)
- Data: None
- States: None
- Permissions: Reporter
- Priority: P1
- Scope: Core

### Block user (BlockUser)

- Status: New in V2
- Role: All roles
- Purpose: Stop someone from contacting you.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Conversations (Conversations)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P1
- Scope: Core

### Verification rejected (VerificationRejected)

- Status: New in V2
- Role: Athlete, Host
- Purpose: Explains why verification failed and what to do next.
- Entry points: Verification appeal (VerificationAppeal)
- Actions and destinations: Account (Profile), Verification appeal (VerificationAppeal), ID and selfie (VerifyID)
- Data: Decision, reason
- States: None
- Permissions: Applicant
- Priority: P0
- Scope: Core

### Verification appeal (VerificationAppeal)

- Status: New in V2
- Role: Athlete, Host
- Purpose: Ask for a second review with supporting files.
- Entry points: Verification rejected (VerificationRejected)
- Actions and destinations: Appeal submitted (AppealSent), Verification rejected (VerificationRejected)
- Data: Appeal text, files
- States: None
- Permissions: Applicant
- Priority: P1
- Scope: Core

### Appeal submitted (AppealSent)

- Status: New in V2
- Role: Athlete, Host
- Purpose: Confirmation of a submitted appeal.
- Entry points: Suspension appeal (SuspensionAppeal), Verification appeal (VerificationAppeal)
- Actions and destinations: Account (Profile)
- Data: None
- States: None
- Permissions: Applicant
- Priority: P1
- Scope: Core

### Account suspended (AccountSuspended)

- Status: New in V2
- Role: All roles
- Purpose: What a suspended member sees when they open the app.
- Entry points: Suspension appeal (SuspensionAppeal)
- Actions and destinations: New support request (SupportNew), Suspension appeal (SuspensionAppeal)
- Data: Suspension record
- States: None
- Permissions: Suspended member
- Priority: P0
- Scope: Core

### Suspension appeal (SuspensionAppeal)

- Status: New in V2
- Role: All roles
- Purpose: Appeal a suspension.
- Entry points: Account suspended (AccountSuspended)
- Actions and destinations: Account suspended (AccountSuspended), Appeal submitted (AppealSent)
- Data: Appeal
- States: None
- Permissions: Suspended member
- Priority: P1
- Scope: Core

### Restricted account (AccountRestricted)

- Status: New in V2
- Role: All roles
- Purpose: Partial restriction with the exact fix.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Document upload (DocumentUpload)
- Data: Restriction reason
- States: None
- Permissions: Member
- Priority: P1
- Scope: Core

### Account recovery (AccountRecovery)

- Status: New in V2
- Role: All roles
- Purpose: Get back in without the usual second factor.
- Entry points: Event-triggered screens (DemoEvents), Recovery identity check (RecoveryVerify)
- Actions and destinations: Recovery identity check (RecoveryVerify), Sign in (SignIn)
- Data: None
- States: Rate limited
- Permissions: Public
- Priority: P0
- Scope: Core

### Recovery identity check (RecoveryVerify)

- Status: New in V2
- Role: All roles
- Purpose: Identity check during recovery.
- Entry points: Account recovery (AccountRecovery)
- Actions and destinations: Account recovery (AccountRecovery), Account secured (SecureAccount)
- Data: Selfie (simulated)
- States: Failed match
- Permissions: Public
- Priority: P0
- Scope: Core

### Privacy preferences (PrivacyPrefs)

- Status: New in V2
- Role: All roles
- Purpose: Control what others see and manage personal data.
- Entry points: Data request (DataRequest), Data retention information (DataRetention), Download your data (DownloadData), Identity document management (IDDocuments)
- Actions and destinations: Conversations (Conversations), Data request (DataRequest), Data retention information (DataRetention), Download your data (DownloadData), Home (Home), Identity document management (IDDocuments), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: Privacy settings
- States: None
- Permissions: Own account
- Priority: P0
- Scope: Core

### Identity document management (IDDocuments)

- Status: New in V2
- Role: All roles
- Purpose: What identity documents ProKribs holds and their status.
- Entry points: Privacy preferences (PrivacyPrefs)
- Actions and destinations: Expiring document notice (DocExpiring), Privacy preferences (PrivacyPrefs)
- Data: Document list
- States: None
- Permissions: Owner
- Priority: P1
- Scope: Core

### Data retention information (DataRetention)

- Status: New in V2
- Role: All roles
- Purpose: Retention for each data type, set by legal.
- Entry points: Privacy preferences (PrivacyPrefs)
- Actions and destinations: Privacy preferences (PrivacyPrefs)
- Data: None
- States: None
- Permissions: Public
- Priority: P1
- Scope: Core

### Data request (DataRequest)

- Status: New in V2
- Role: All roles
- Purpose: Start an access, correction or deletion request.
- Entry points: Privacy preferences (PrivacyPrefs)
- Actions and destinations: Download your data (DownloadData), Privacy preferences (PrivacyPrefs)
- Data: None
- States: None
- Permissions: Own account
- Priority: P1
- Scope: Core

### Download your data (DownloadData)

- Status: New in V2
- Role: All roles
- Purpose: Status of a data export.
- Entry points: Data request (DataRequest), Privacy preferences (PrivacyPrefs)
- Actions and destinations: Privacy preferences (PrivacyPrefs)
- Data: Export job
- States: Ready, expired
- Permissions: Own account
- Priority: P2
- Scope: Core

### Deletion confirmation (DeletionConfirmed)

- Status: New in V2
- Role: All roles
- Purpose: After confirming delete account.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Welcome (Main)
- Data: None
- States: None
- Permissions: Own account
- Priority: P1
- Scope: Core

### Security activity history (SecurityActivity)

- Status: New in V2
- Role: All roles
- Purpose: Recent sign ins and security changes.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Account secured (SecureAccount), Security and privacy (Security)
- Data: Security events
- States: None
- Permissions: Own account
- Priority: P1
- Scope: Core


## Protection (proposed)

### Protection overview (ProtectionOverview)

- Status: New in V2
- Role: Athlete, Host
- Purpose: Hub for proposed protection products.
- Entry points: Trade and release protection (ProtectCancel), Protection claim (ProtectClaim), Protection comparison (ProtectCompare), Damage protection (ProtectDamage), Deposit alternative (ProtectDeposit), Host protection (ProtectHost), Host liability (ProtectLiability), Renters insurance (ProtectRenters)
- Actions and destinations: Account (Profile), Trade and release protection (ProtectCancel), Protection comparison (ProtectCompare), Damage protection (ProtectDamage), Deposit alternative (ProtectDeposit), Host protection (ProtectHost), Host liability (ProtectLiability), Renters insurance (ProtectRenters)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Renters insurance (ProtectRenters)

- Status: New in V2
- Role: Athlete
- Purpose: Proposed: covers your belongings and liability while you stay.
- Entry points: Protection overview (ProtectionOverview)
- Actions and destinations: Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Damage protection (ProtectDamage)

- Status: New in V2
- Role: Athlete
- Purpose: Proposed: could cover accidental damage instead of using your deposit.
- Entry points: Protection overview (ProtectionOverview)
- Actions and destinations: Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Deposit alternative (ProtectDeposit)

- Status: New in V2
- Role: Athlete
- Purpose: Proposed: pay a small fee instead of holding a deposit.
- Entry points: Protection overview (ProtectionOverview)
- Actions and destinations: Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Trade and release protection (ProtectCancel)

- Status: New in V2
- Role: Athlete
- Purpose: Proposed: could cover remaining rent if you're traded or released mid-stay.
- Entry points: Protection overview (ProtectionOverview)
- Actions and destinations: Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Host protection (ProtectHost)

- Status: New in V2
- Role: Host
- Purpose: Proposed: could cover damage beyond the deposit for hosts.
- Entry points: Protection overview (ProtectionOverview)
- Actions and destinations: Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Host liability (ProtectLiability)

- Status: New in V2
- Role: Host
- Purpose: Proposed: could cover injuries at the property.
- Entry points: Protection overview (ProtectionOverview)
- Actions and destinations: Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Protection comparison (ProtectCompare)

- Status: New in V2
- Role: Athlete
- Purpose: How a deposit compares with a proposed alternative.
- Entry points: Protection overview (ProtectionOverview)
- Actions and destinations: Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future

### Protection claim (ProtectClaim)

- Status: New in V2
- Role: Athlete, Host
- Purpose: Future claim flow, pointing to the live deposit claim.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: File a damage claim (DamageClaim), Protection overview (ProtectionOverview)
- Data: None
- States: None
- Permissions: Signed in
- Priority: P3
- Scope: Future


## App states

### Something went wrong (ErrorScreen)

- Status: Original V1 (V1 ref 72)
- Role: All roles
- Purpose: Something went wrong.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Contact us (Contact), Home (Home)
- Data: None
- States: Error
- Permissions: Any
- Priority: P1
- Scope: Core

### No access (NoAccess)

- Status: Original V1 (V1 ref 36)
- Role: All roles
- Purpose: Not allowed to view this.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Home (Home)
- Data: None
- States: Unauthorized
- Permissions: Any
- Priority: P1
- Scope: Core

### No homes found (NoResults)

- Status: Original V1 (V1 ref 44)
- Role: Athlete
- Purpose: No homes match the search.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Filters (Filters), Notifications (Notifications), Search and map (Search)
- Data: None
- States: Empty
- Permissions: Athlete
- Priority: P1
- Scope: Core

### No connection (Offline)

- Status: Original V1 (V1 ref 71)
- Role: All roles
- Purpose: No connection.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Check-in details unlocked (CheckInDetails), Home (Home)
- Data: None
- States: Offline
- Permissions: Any
- Priority: P1
- Scope: Core

### Session timed out (SessionExpired)

- Status: Original V1 (V1 ref 35)
- Role: All roles
- Purpose: Session timed out.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Home (Home), Sign in (SignIn)
- Data: None
- States: Expired
- Permissions: Any
- Priority: P1
- Scope: Core

### Loading state (LoadingState)

- Status: New in V2
- Role: All roles
- Purpose: Pattern for any list while data loads.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Conversations (Conversations), Home (Home), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: None
- States: Loading
- Permissions: Any
- Priority: P0
- Scope: Core

### Empty state (EmptyState)

- Status: New in V2
- Role: All roles
- Purpose: Pattern for an empty list with one clear next step.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Conversations (Conversations), Home (Home), My trips (MyTrips), Account (Profile), Search and map (Search)
- Data: None
- States: Empty
- Permissions: Any
- Priority: P0
- Scope: Core

### Pending / processing state (ProcessingState)

- Status: New in V2
- Role: All roles
- Purpose: In-flight state for actions that wait on a server.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: None
- Data: None
- States: Pending
- Permissions: Any
- Priority: P0
- Scope: Core

### Rejected state (RejectedState)

- Status: New in V2
- Role: All roles
- Purpose: Pattern for a declined request with the reason and a way forward.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Conversations (Conversations), Team dashboard (TeamDashboard), Search properties for athletes (TeamSearch)
- Data: None
- States: Rejected
- Permissions: Any
- Priority: P1
- Scope: Core

### Expired state (ExpiredState)

- Status: New in V2
- Role: All roles
- Purpose: Pattern for expired invites, links and offers.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Welcome (Main), Sign in (SignIn), New support request (SupportNew)
- Data: None
- States: Expired
- Permissions: Any
- Priority: P1
- Scope: Core

### Confirmation dialog (ConfirmState)

- Status: New in V2
- Role: All roles
- Purpose: Pattern for confirming risky or hard to undo actions.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Autopay settings (Autopay), Financial overview (FinOverview)
- Data: None
- States: Confirmation
- Permissions: Any
- Priority: P0
- Scope: Core

### Retry state (RetryState)

- Status: New in V2
- Role: All roles
- Purpose: Pattern for a failed load with a retry.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Financial overview (FinOverview)
- Data: None
- States: Error, retrying
- Permissions: Any
- Priority: P0
- Scope: Core

### Maintenance mode (MaintenanceMode)

- Status: New in V2
- Role: All roles
- Purpose: What members see during planned downtime.
- Entry points: App states gallery (StatesGallery)
- Actions and destinations: Report an urgent issue (UrgentIssue)
- Data: None
- States: Maintenance
- Permissions: Any
- Priority: P1
- Scope: Core

### App states gallery (StatesGallery)

- Status: New in V2
- Role: Product team
- Purpose: Index of all state patterns for the team and developers.
- Entry points: Prototype role switcher (DemoHub)
- Actions and destinations: Restricted account (AccountRestricted), Confirmation dialog (ConfirmState), Empty state (EmptyState), Something went wrong (ErrorScreen), Expired state (ExpiredState), Loading state (LoadingState), Maintenance mode (MaintenanceMode), No access (NoAccess), No homes found (NoResults), No connection (Offline), Payment confirmation (PaymentConfirmation), Pending / processing state (ProcessingState), Rejected state (RejectedState), Retry state (RetryState), Session timed out (SessionExpired)
- Data: None
- States: None
- Permissions: Internal
- Priority: P1
- Scope: Core


## Account and settings

### Appearance (Appearance)

- Status: Original V1 (V1 ref 27)
- Role: All roles
- Purpose: Light, dark or system theme.
- Entry points: Account (Profile)
- Actions and destinations: Account (Profile)
- Data: None
- States: None
- Permissions: Own account
- Priority: P2
- Scope: Core

### Account (Profile)

- Status: Improved in V2 (V1 ref 17)
- Role: All roles
- Purpose: Account menu.
- Entry points: Active stay (ActiveStay), Appeal submitted (AppealSent), Appearance (Appearance), Contact us (Contact), Conversations (Conversations), Current tenants (CurrentTenants), Document center (DocumentCenter), Earnings transaction history (EarningsHistory), Empty state (EmptyState), FAQ (FAQ), Financial overview (FinOverview), Home (Home), Host earnings overview (HostEarnings), Host today (HostHome), Host maintenance inbox (HostMaintInbox), Property performance overview (HostPerformance), Upcoming reservations (HostReservations), Host review management (HostReviews), Invoice history (Invoices), Listing approval status (ListingApprovalStatus), Loading state (LoadingState), Maintenance dashboard (MaintDashboard), Maintenance request details (MaintDetail), Maintenance history (MaintHistory), My trips (MyTrips), Notification center (NotificationCenter), Notification preferences (NotificationPrefs), Notifications (Notifications), Payment methods (PaymentMethods), Payout details (PayoutDetail), Payouts (Payouts), Property portfolio (Portfolio), Privacy preferences (PrivacyPrefs), Individual property dashboard (PropertyDashboard), Protection overview (ProtectionOverview), Recently viewed (RecentlyViewed), Refund status (RefundStatus), Relocation dashboard (RelocationDashboard), Saved homes (Saved), Saved searches (SavedSearches), Search and map (Search), Security and privacy (Security), Signed agreements (SignedAgreements), Transaction history (Transactions), Trip (Trip), Upcoming departures (UpcomingDepartures), Upcoming payments (UpcomingPayments), Verification rejected (VerificationRejected)
- Actions and destinations: Appearance (Appearance), Contact us (Contact), Conversations (Conversations), FAQ (FAQ), Home (Home), Host today (HostHome), Terms of Service (LegalDoc), My trips (MyTrips), Notifications (Notifications), Payment schedule (Payments), Saved homes (Saved), Search and map (Search), Security and privacy (Security)
- Data: None
- States: None
- Permissions: Own account
- Priority: P0
- Scope: Core
- V2 changes: Version label; Tab bar now opens My trips and Inbox


## Prototype tools

### Prototype role switcher (DemoHub)

- Status: New in V2
- Role: Product team
- Purpose: Switch between athlete, host, team and admin views in the prototype.
- Entry points: Event-triggered screens (DemoEvents)
- Actions and destinations: Admin dashboard (AdminDashboard), Review queues (AdminQueues), Restricted administrator view (AdminRestricted), Event-triggered screens (DemoEvents), Document center (DocumentCenter), Financial overview (FinOverview), Home (Home), Host earnings overview (HostEarnings), Host today (HostHome), Host maintenance inbox (HostMaintInbox), Messaging mode (decision preview) (MessagingPolicy), My trips (MyTrips), Property portfolio (Portfolio), Relocation dashboard (RelocationDashboard), App states gallery (StatesGallery), Active housing assignments (TeamAssignments), Team housing budget (TeamBudget), Team dashboard (TeamDashboard)
- Data: None
- States: None
- Permissions: Prototype only
- Priority: P0
- Scope: Prototype

### Event-triggered screens (DemoEvents)

- Status: New in V2
- Role: Product team
- Purpose: Direct links to screens that a notification or system event opens.
- Entry points: Prototype role switcher (DemoHub)
- Actions and destinations: Account recovery (AccountRecovery), Property rejection (AdminPropertyReject), Block user (BlockUser), Accepted booking (BookingAccepted), Change booking dates (ChangeDates), Deletion confirmation (DeletionConfirmed), Prototype role switcher (DemoHub), Disputed booking (DisputedBooking), Already registered (DuplicateAccount), Host agreements (HostAgreements), Pending signature (LeasePending), Listing rejection and correction (ListingCorrection), Listing preview (ListingPreview), More info needed (MoreInfoNeeded), Proof of ownership (OwnershipProof), Payment didn't go through (PaymentFailed), Payout failure (PayoutFailure), Photos locked until approved (PhotosLocked), Protection claim (ProtectClaim), Turn on notifications (PushPermission), Recently viewed (RecentlyViewed), Refund request (RefundRequest), Relocation completed (RelocCompleted), Upcoming relocation (RelocUpcoming), Request declined (RequestDeclined), Booking request details (RequestDetails), Request expired (RequestExpired), Pick up where you left off (ResumeSignup), Security activity history (SecurityActivity), Too many attempts (SignInLocked), Strike notice (StrikeNotice), Athlete approval (athlete view) (TeamAthleteApproval), Upcoming departures (TeamDepartures), Emergency relocation (team) (TeamEmergencyReloc), Team staff invite (TeamInvite), Housing reassignment (TeamReassign)
- Data: None
- States: None
- Permissions: Prototype only
- Priority: P1
- Scope: Prototype

