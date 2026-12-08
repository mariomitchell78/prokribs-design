# Changelog

## Design V2 final (branch design-v2)

### Fixed
- 134 buttons on 59 screens did nothing when tapped. Every button now does something: opens the next screen, acts as a single or multi choice (reasons, filters, role pickers, categories), steps a number (guests and pets), or shows a short message for an action the prototype can only simulate (downloads, uploads, share sheet, maps, exports). Buttons the design shows as disabled until a step is done stay disabled.
- The Home "Near your facility" carousel now scrolls sideways and runs edge to edge instead of being clipped.
- The showcase role filter missed 37 team screens because they were labeled "Team coordinator" while the filter looked for "Team staff". Role metadata now uses the five project roles: Athlete, Host, Team housing coordinator, Administrator and Restricted administrator.

### Changed
- The repository root now holds the V2 build, so GitHub Pages serves V2 once design-v2 is merged into main. Root index.html is the V2 showcase; Main.html still starts the app flow.
- PRODUCT_REQUIREMENTS lists Team housing coordinator, Administrator and Restricted administrator as separate roles.
- FRONTEND_HANDOFF lists every simulated action as a backend or device dependency.

### Added
- design/tools/wire.py and runtime support for prototype behavior on unwired buttons.
- design/tools/release.sh: one command to build, screenshot, regenerate docs and check.
- check_v2.js now fails on inert buttons and ignores content inside horizontally scrolling rows.
- .gitignore for Python caches, which were committed by mistake and are now removed.

## Design V2 (branch design-v2, not yet merged or published)

### Added
- 228 new screens across 18 modules: athlete financial center, booking lifecycle, leases and document center, maintenance, relocation, host property management, team housing portal, administration, notifications and support, discovery, privacy and trust, protection (proposed), app states and a prototype role switcher.
- Central demo finance model (finance.py) so every amount agrees across athlete, host, team and admin screens. Three fictional bookings: PK-1042, PK-1057 (with a final partial month) and PK-1063.
- Nine end to end journeys with a step by step journey player.
- Showcase directory with search, module, role, priority, scope and status filters, light and dark previews, NEW and IMPROVED badges and counts that treat light and dark as one screen.
- Docs: DESIGN_INVENTORY, USER_FLOWS, DESIGN_SYSTEM, PRODUCT_REQUIREMENTS, PRODUCT_DECISIONS, FRONTEND_HANDOFF and this changelog.
- Interactive controls: segmented tabs, filter chips, live search, calendars, confirmation sheets, signature pad.

### Changed (27 V1 screens improved)
- Replaced every bracket placeholder with fictional demo data, illustrations or a "Decision pending" pill.
- Removed invented claims: "24/7" support, "A real person, any time" and "Average answer time: under 2 minutes".
- Checkout shows the taxes line from the finance model.
- Athlete tab bar now opens My trips and the Inbox list; host tab bar matches V2; admin dashboard gains a tab bar.
- Listing links to host profile, commute, amenities, rules, availability, neighborhood, share and report.
- Notifications links to the new notification center and preferences.
- Team housing invite button opens the invite flow.

### Unchanged
- Visual identity: logo, black, ProKribs blue #268EF1 and white, type, spacing and component styling.

### Not done in V2
- GitHub Pages still serves V1 until design-v2 is merged. Publishing V2 needs approval.
- The Claude canvas still holds V1 only (file limit).
- No React Native, backend, payments or authentication were built.

## Design V1
- 78 screens in light and dark, rebranded to the ProKribs logo and colors, published to GitHub Pages.
