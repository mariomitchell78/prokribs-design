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
| design/docs/DESIGN_INVENTORY.md | Every screen with role, purpose, entry points, destinations, data, states, permissions, priority and scope |
| design/docs/USER_FLOWS.md | Journeys as ordered steps |

## Build the showcase locally

```
python3 design/tools/build_v2.py . /tmp/v2site
NODE_PATH=$(npm root -g) node design/tools/shoot.js /tmp/v2site
python3 design/tools/thumbs.py /tmp/v2site
python3 design/tools/gen_docs.py /tmp/v2site design/docs
```

Then open /tmp/v2site/index.html. Each screen page accepts ?theme=Dark or ?theme=Light.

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

Working in the HTML: navigation between all screens, tab bars, segmented tabs, filter chips, live search on Users, Inbox and Transactions, calendars, confirmation sheets, toggles, signature pad, theme switching and the role switcher (DemoHub). Form submissions are simulated and move to the next screen.

## Known gaps for engineering

- Real property photography and map provider.
- Stripe Elements and Stripe Connect onboarding screens are represented, not integrated.
- Identity verification vendor screens are represented by our own capture screens.
- Desktop admin portal is recommended but not designed.
- Push notification payloads and deep links need mapping to the event screens listed in USER_FLOWS.md.
