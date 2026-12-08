# ProKribs frontend handoff

For the team building the React Native app. The design is an HTML prototype; do not embed it in a WebView. Rebuild the screens natively using the tokens and components in DESIGN_SYSTEM.md.

## Where things are

| Path | What |
| --- | --- |
| design/src/*.dc.html | Every screen. One file per screen; light and dark come from the theme prop |
| design/tools/kit.py, kit2.py | Component library used to generate screens. The function list maps to RN components |
| design/tools/finance.py | Demo finance model. Mirrors the calculations the backend must own |
| design/tools/m_*.py | Screen definitions by module, with metadata |
| design/tools/existing_meta.py | Metadata for the 78 V1 screens |
| design/tools/journeys.py | The nine end to end journeys |
| design/tools/wire.py | Prototype behavior for buttons the templates leave without a handler: navigation, simulated actions, choice groups |
| design/tools/release.sh | One command build, screenshot, docs and check |
| design/docs/DESIGN_INVENTORY.md | Every screen with role, purpose, entry points, destinations, data, states, permissions, priority and scope |
| design/docs/USER_FLOWS.md | Journeys as ordered steps |

## Build the showcase locally

```
design/tools/release.sh
```

This rebuilds every screen into the repository root (the folder GitHub Pages serves), takes the thumbnails, regenerates DESIGN_INVENTORY.md and USER_FLOWS.md, and runs check_v2.js. The check fails if any screen has a layout overflow, an unfilled placeholder, a script error or a button with no behavior. It needs python3 with Pillow and node with Playwright.

To build somewhere else without touching the root: `python3 design/tools/build_v2.py . /tmp/v2site`. Each screen page accepts ?theme=Dark or ?theme=Light.

## Suggested app structure

- Navigation: one tab navigator per role (athlete, host, team, admin) using the tab bars in kit2.NAVS. Role switching happens at sign in, not inside one navigator.
- Screen names: keep the design names (for example FinOverview, TeamApproval) as route names so the inventory stays a usable spec.
- Theme: a ThemeProvider exposing the --pk tokens; follow system setting with an in-app override (Appearance screen).
- Data: every screen lists its data in the inventory. Treat finance.py as a reference for display only; the backend is the source of truth for prices, fees, taxes, balances and payouts.

## Shared components to build first

TopBar, TabBar, Button, StickyFooter, Card, Rows, ListItem, StatusPill, PendingPill, FutureRibbon, Banner, StatTile, Timeline, SegmentedTabs, FilterChips, SearchBar, Calendar, BottomSheet and ConfirmDialog, Field set, SignaturePad, FinanceSummary, StateScreen, Skeleton.

## Rules carried from the briefs

- Never show the total stay cost as the first payment.
- Use fictional demo data only; no real identity documents, bank details or card numbers.
- Team staff only see athletes and housing records they are authorized to manage. Enforce on the server, not just by hiding UI.
- Restricted admins: hide locked areas and block them on the server.
- Show "Decision pending" anywhere a policy is not set. Do not hard code policies listed in PRODUCT_DECISIONS.md.
- Do not show guaranteed response times or emergency service availability.
- Protection and relocation services are future concepts; keep them behind a feature flag.

## Interactions in the prototype

Working in the HTML: navigation between all screens, every button (none is inert), single and multi choice groups, number steppers, tab bars, segmented tabs, filter chips, live search on Users, Inbox and Transactions, calendars, confirmation sheets, toggles, signature pad, theme switching and the role switcher (DemoHub). Form submissions are simulated and move to the next screen.

## Simulated actions (future backend or device dependencies)

These buttons show a short message in the prototype instead of doing the real thing. Each one is a backend call, a device API or a vendor SDK the app must supply. Defined in design/tools/wire.py.

| Screen | Button | What the prototype says |
| --- | --- | --- |
| All screens | Previous month | The prototype shows one sample month. The app pages through months here. |
| All screens | Next month | The prototype shows one sample month. The app pages through months here. |
| All screens | Add photos | Photo added. Uploads are simulated in the prototype. |
| All screens | Add photo | Photo added. Uploads are simulated in the prototype. |
| All screens | Download PDF | PDF download is simulated in the prototype. |
| AddCard | Pay with Apple Pay | Apple Pay is simulated. The app uses Stripe's wallet sheet here. |
| AdminAudit | Export log | Audit log export is simulated in the prototype. |
| AthleteProfile | Prove your status | File attached. Uploads are simulated in the prototype. |
| AttachmentPreview | Save | Saved to your documents. |
| CheckInDetails | Get directions | The app opens the phone's maps app here. |
| Devices | Sign out all other devices | Signed out of all other devices. |
| DocumentDetail | Download | PDF download is simulated in the prototype. |
| DocumentDetail | Share | The app opens the phone's share sheet here. |
| DocumentUpload | Take a photo or choose a file | File attached. Uploads are simulated in the prototype. |
| EarlyExit | Add proof | File attached. Uploads are simulated in the prototype. |
| Inbox | Send | Message sent. |
| LeasePending | Send a reminder | Reminder sent to the host. |
| Listing | Save | Saved to your homes. |
| MoreInfoNeeded | Upload a new document | File attached. Uploads are simulated in the prototype. |
| PhotosLocked | Save this home | Saved to your homes. |
| RecentlyViewed | Clear history | Recently viewed homes cleared. |
| Search | Sort: commute | Sorted by commute time to the practice facility. |
| ShareListing | Copy link | Private link copied. It expires in 7 days. |
| TeamPendingInvite | Resend invite | Invite sent again. |
| TeamReportExport | Export | Report export is simulated. The app emails a CSV or PDF here. |
| TeamTradeReloc | Invite Phoenix coordinator | Invite sent to the Phoenix housing coordinator. |
| UrgentIssue | Call ProKribs now | Calling is simulated. Support hours and phone line are a pending decision (D9). |

## Known gaps for engineering

- Real property photography and map provider.
- Stripe Elements and Stripe Connect onboarding screens are represented, not integrated.
- Identity verification vendor screens are represented by our own capture screens.
- Desktop admin portal is recommended but not designed.
- Push notification payloads and deep links need mapping to the event screens listed in USER_FLOWS.md.
