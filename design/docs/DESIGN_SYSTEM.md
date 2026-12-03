# ProKribs design system

Everything here is implemented in design/tools/kit.py and design/tools/kit2.py. The React Native build should map these one to one into theme tokens and components.

## Brand

- Logo: ProKribs wordmark with house mark. Dark theme uses the white wordmark, light theme uses the black wordmark.
- Brand colors: black, ProKribs blue #268EF1, white.
- Visual identity is unchanged from the approved V1 rebrand.

## Color tokens

Every screen reads colors from CSS variables (--pk-*). The theme prop (Dark or Light) swaps the whole set.

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| bg | #F5F6F8 | #0A0B0D | Screen background |
| bar | #FFFFFF | #101215 | Tab bar, sticky footers |
| card | #FFFFFF | #16181C | Cards and rows |
| card2 | #EEF0F3 | #1E2126 | Inset surfaces, image wells |
| fill | #E3E6EA | #2A2E35 | Skeletons, progress tracks, avatars |
| line | #DDE1E6 | #2A2E35 | Borders |
| divider | #ECEEF1 | #22252B | Row separators |
| text | #0A0B0D | #F5F7FA | Primary text |
| muted | #5A616C | #A1A8B3 | Secondary text |
| accent | #268EF1 | #268EF1 | Primary buttons, selection |
| on-accent | #000000 | #000000 | Text on accent |
| accent-text | #1A6FC4 | #5AAAF5 | Links and accent text that must pass contrast |
| accent-soft | #E3F0FD | #10233A | Accent backgrounds |
| success / success-soft | #1F8A55 / #E2F5EA | #5FD3A0 / #12301F | Paid, verified, approved |
| warning / warning-soft | #A65F00 / #FFF1DD | #F5A54A / #3A2810 | Pending, due soon, decision pending |
| danger / danger-soft | #C0392B / #FDE7E4 | #FF8A80 / #3A1616 | Failed, rejected, destructive |

## Type

- Display and headings: Outfit 700 and 800.
- Body and UI: Inter 400, 500, 600, 700.
- Screen title 30px, section title 20px, body 15px, secondary 13px, captions 11 to 12px.

## Layout

- Frame 390 x 844 (iPhone 14 to 16 size). Side padding 20px. Top padding 56px for the status bar, bottom 30px for the home indicator.
- Vertical rhythm: 14 to 16px between blocks, 8 to 10px inside groups.
- Corner radius: 14px for buttons and fields, 16px for cards, 999px for pills, 36px for the device frame.
- Touch targets at least 44 x 44. Rows are at least 46px tall. Primary buttons are 54px tall.

## Components

| Component | Function in kit | Notes |
| --- | --- | --- |
| Top bar | topbar(title, back, close, right) | Back or close button, optional right action |
| Tab bar | tabbar(role, active) | One per role: athlete, host, team, admin |
| Buttons | button(text, href, kind) | primary, secondary, danger, ghost, disabled |
| Sticky footer | footer(*buttons, note) | Primary action stays at the bottom |
| Card and rows | card(), rows(), kv() | Label left, value right |
| List items | items([...]) | Leading icon, avatar or thumbnail; trailing status or amount |
| Status pill | status(word) | Maps each status word to a tone so Paid, Pending, Failed and others look the same everywhere |
| Decision pending pill | pending(text) | Marks any value that depends on an unmade business decision |
| Future ribbon | future_ribbon() | Marks proposed features pending commercial and legal approval |
| Demo note | demo_note(text) | Marks sample legal content that is not final |
| Verified badge | verified_badge(ok, text) | Identity and ownership checks |
| Banner | banner(title, text, tone, icon) | Inline notice |
| Stat tile | stat(value, label, tone) | Dashboard numbers |
| Bar chart | bars(values, labels) | Earnings and budget trends |
| Progress | progress(pct) | Steps and budgets |
| Timeline | timeline(steps) | done, now, todo |
| Segmented tabs | segtabs(key, labels) + panel() | Interactive |
| Filter chips | chips(key, labels) | Interactive, can drive live filtering |
| Search | searchbar(placeholder, key) | Live filtering where the screen has data |
| Calendar | calendar(month, start_dow, days, key) | Tap to select, booked and blocked states |
| Bottom sheet and dialog | sheet(key, title, body, primary) + open_btn() | Confirmation for risky actions |
| Signature pad | signature_pad(key) | Simulated signature |
| Fields | field, textarea, select, otp, choices, toggle | Forms |
| Illustrations | art(kind), thumb(kind), map_art() | Stand-ins for property photos and maps |
| Finance summary | finsummary(booking, view) | Same numbers for athlete, host, team and admin |
| State screen | state_screen(icon, tone, title, text) | Success, empty, error, expired and similar |
| Skeleton | skeleton(lines) | Loading pattern |

## Status vocabulary

Use these words exactly so pills look the same everywhere: Active, Approved, Assigned, Cancelled, Completed, Confirmed, Declined, Disputed, Draft, Due, Emergency, Escalated, Expired, Failed, Housed, In progress, Invited, Live, Needs changes, Not started, Open, Paid, Paused, Pending, Pending signature, Proposed, Refunded, Rejected, Released, Requested, Resolved, Routine, Scheduled, Searching, Signed, Suspended, Under review, Unverified, Upcoming, Urgent, Verified. Any other word renders as a neutral pill.

## Money

- All amounts come from design/tools/finance.py in integer cents.
- Format: $6,600 for whole dollars, $2,278.35 when cents exist.
- The first payment is never the total stay cost.

## Accessibility

- Text and accent text tokens are chosen for WCAG AA contrast on their backgrounds in both themes.
- Icons in buttons have text labels; icon-only buttons have aria-label.
- Status is never shown by color alone; every pill has a word.
- Interactive controls are real buttons, links and inputs.
