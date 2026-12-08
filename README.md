# ProKribs App Design Prototype

Clickable HTML prototype of the ProKribs mobile app, a private housing marketplace for professional athletes, property hosts and team housing staff. It is the design source for the React Native app.

- 306 screens, each in light and dark mode, across 18 modules
- 9 end to end journeys with a step by step player (journeys.html)
- Five roles: Athlete, Host, Team housing coordinator, Administrator, Restricted administrator
- Every button does something; actions that need a real backend or device are simulated and listed in the handoff doc

Open index.html to browse every screen with filters by module, role, priority and scope, or Main.html to start the app flow. DemoHub.html switches between the role views.

Names, prices, photos and documents are fictional demo data. This is a design prototype, not a live product: nothing is connected to payments, identity checks or a server.

## Docs

All in design/docs:

| File | What |
| --- | --- |
| DESIGN_INVENTORY.md | Every screen with role, purpose, entry points, destinations, data, states, permissions, priority and scope |
| USER_FLOWS.md | The nine journeys as ordered steps |
| DESIGN_SYSTEM.md | Tokens, type, components and theming |
| PRODUCT_REQUIREMENTS.md | Roles and requirements by module |
| PRODUCT_DECISIONS.md | Assumptions used and the open business decisions (D1 to D14) |
| FRONTEND_HANDOFF.md | How to rebuild this natively, simulated actions, known gaps |
| CHANGELOG.md | What changed in each version |

## Build

```
design/tools/release.sh
```

Rebuilds the screens from design/src and design/tools into the repository root, takes thumbnails, regenerates the inventory and flows, and runs the checks. Needs python3 with Pillow and node with Playwright. The tools folder at the root holds the shared runtime and the original V1 export scripts.
