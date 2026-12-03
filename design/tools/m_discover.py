from kit2 import *
from reg import add

B = BOOKINGS["PK-1042"]
NAV = ("athlete", "Search")
L = "Modern 3BR with home gym"

add("ListingRules", "Listing rules", screen("House rules", [
    topbar("House rules", back="Listing"),
    rows([("Guests", "Up to 4 overnight"), ("Pets", "1 dog under 50 lb"), ("Parties", "Not allowed"), ("Smoking", "Not allowed, including vaping"), ("Quiet hours", "10 PM to 7 AM"), ("Minimum stay", "31 nights")]),
    banner("Two strike policy", "A confirmed rule break is a strike. A second strike can end the stay.", "warning", "flag"),
    p("Rules are set by the host and shown in the stay agreement.", 12),
    footer(button("Read the two strike policy", "HouseRules", "secondary")),
]), "discover", "Athlete", "Host rules for this home before requesting.", "P0",
    data="Listing rules", states="", perm="Public listing data")

AM = [("Workspace", [("wifi", "Wi-Fi 1 Gbps"), ("laptop", "Desk and monitor")]), ("Recovery", [("bolt", "Home gym"), ("water", "Cold plunge"), ("sun", "Sauna")]),
      ("Living", [("home", "Full kitchen"), ("sofa", "Fully furnished"), ("car", "2 car garage")]), ("Safety", [("lock", "Smart lock"), ("shield", "Gated community"), ("camera", "Exterior cameras only")])]
add("Amenities", "Amenities", screen("Amenities", [
    topbar("Amenities", back="Listing"),
    *[card(f'<div style="font-weight: 600; margin-bottom: 8px">{g}</div>' + "".join(f'<div style="display: flex; align-items: center; gap: 10px; padding: 6px 0; font-size: 14px">{icon(ic, 18, "var(--pk-accent-text)")}{t}</div>' for ic, t in xs), pad="12px 16px") for g, xs in AM],
]), "discover", "Athlete", "Full amenity list grouped by what athletes care about.", "P1",
    data="Amenities", states="", perm="Public")

CMP = [("Monthly rent", "$6,000", "$5,200"), ("Due today", money(B.due_today), "$6,220"), ("To facility", "14 min", "11 min"), ("Bedrooms", "3", "2"), ("Home gym", "Yes", "No"), ("Pets", "1 dog", "Not allowed"), ("Host", "Verified · 4.9", "Verified · 4.7")]
add("CompareListings", "Property comparison", screen("Compare", [
    topbar("Compare", back="Saved"),
    grid([art("living", 90, 12, "Summerlin 3BR"), art("kitchen", 90, 12, "Arcadia 2BR")], 2, 8),
    card("".join(f'<div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; padding: 9px 0; font-size: 13px; {"border-bottom: 1px solid var(--pk-divider)" if i < len(CMP) - 1 else ""}"><span style="color: var(--pk-muted)">{k}</span><span style="font-weight: 600">{a}</span><span style="font-weight: 600">{b}</span></div>' for i, (k, a, b) in enumerate(CMP)), pad="4px 14px"),
    p("Due today is the first period plus fee and deposit. Arcadia shown as an example.", 12),
    footer(button("Request Summerlin 3BR", "BeforeRequest"), button("Request Arcadia 2BR", "BeforeRequest", "secondary")),
]), "discover", "Athlete", "Side by side comparison of saved homes.", "P1",
    data="2 to 3 listings", states="Fewer than 2 saved", perm="Athlete")

add("CommuteDetails", "Commute details", screen("Commute", [
    topbar("Commute", back="Listing"), map_art(180, ((30, 110, "Home", "place"), (200, 40, "Facility", "place"))),
    rows([("Sentinels practice facility", "14 min · 6.2 mi"), ("Arena (game nights)", "22 min · 14 mi"), ("Airport", "18 min"), ("Nearest grocery", "4 min")]),
    p("Drive times at 8 AM on weekdays. Exact address unlocks after booking.", 12),
]), "discover", "Athlete", "Drive times to facility, arena and airport.", "P1",
    data="Facility locations, route times", states="Location approximate", perm="Public; exact address after booking")

add("Neighborhood", "Neighborhood information", screen("Neighborhood", [
    topbar("Summerlin", back="Listing"), art("exterior", 150, 16, "Summerlin, Las Vegas"),
    p("Quiet, master-planned area on the west side with trails and parks. Popular with players who want privacy."),
    rows([("Feel", "Quiet, residential"), ("Walkable", "Low, car needed"), ("Nearby", "Downtown Summerlin shops, Red Rock Canyon")]),
    p("Descriptions are written by ProKribs, not the host.", 12),
]), "discover", "Athlete", "What the area is like.", "P2",
    data="Neighborhood content", states="", perm="Public")

cal, calc = calendar("February 2027", 1, 28, "pa", booked=tuple(range(1, 4)))
add("PropertyAvailability", "Property availability", screen("Availability", [
    topbar("Availability", back="Listing"), cal,
    hstack([f'<span style="display: flex; align-items: center; gap: 6px; font-size: 12px; color: var(--pk-muted)"><span style="width: 10px; height: 10px; border-radius: 3px; background: var(--pk-fill)"></span>Booked</span>',
            f'<span style="display: flex; align-items: center; gap: 6px; font-size: 12px; color: var(--pk-muted)"><span style="width: 10px; height: 10px; border-radius: 3px; border: 1px solid var(--pk-line)"></span>Open</span>']),
    rows([("Next open", "Feb 4, 2027"), ("Open through", "Jun 30, 2027"), ("Minimum stay", "31 nights")]),
    footer(button("Pick dates", "Dates")),
], controls=[calc]), "discover", "Athlete", "Open and booked dates before picking a stay.", "P1",
    data="Availability", states="", perm="Public")

add("HostProfile", "Host profile", screen("Host", [
    topbar("Host", back="Listing"),
    hstack([avatar("DR", 64), f'<div style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 18px; font-weight: 700">Dana R.</span>{verified_badge(True, "Identity and ownership verified")}</div>']),
    grid([stat("4.9", "Rating"), stat("11", "Athlete stays"), stat("1 h", "Typical reply")], 3),
    p("Former college trainer. I keep the home gym stocked and the place quiet."),
    items([{"title": L, "sub": "Summerlin · $6,000/mo", "href": "Listing", "lead": thumb("living")}, {"title": "Desert modern 2BR", "sub": "Henderson · in review", "lead": thumb("exterior")}]),
    p("Last names and contact details stay private until a booking is confirmed.", 12),
]), "discover", "Athlete", "Who the host is, with verification and track record.", "P1",
    data="Host public profile", states="", perm="Public profile fields only")

add("ShareListing", "Secure listing share", screen("Share", [
    topbar(close="Listing"), hero("share", "accent"), h1("Share this home"),
    p("Send to an agent, family member or team staff. The link shows photos and price, never the address."),
    rows([("Link expires", "In 7 days"), ("Shows exact location", toggle(False)), ("Require sign in", toggle(True))]),
    field("Link", "prokribs.example/s/7Q2-XK"),
    footer(button("Copy link", None, "primary", "share")),
]), "discover", "Athlete", "Share a listing privately with an expiring link.", "P2",
    data="Share link settings", states="Expired link", perm="Signed in users")

add("ReportListing", "Report listing", screen("Report", [
    topbar("Report listing", back="Listing"),
    choices(["Photos don't match", "Looks like a scam", "Asks to pay outside ProKribs", "Discriminatory", "Something else"], 2),
    textarea("Details", "", "Optional", 70),
    p("We review every report. The host isn't told who reported.", 12),
    footer(button("Send report", "Listing")),
]), "discover", "Athlete", "Flag a listing that seems wrong or unsafe.", "P1",
    data="Report", states="", perm="Signed in")

add("RecentlyViewed", "Recently viewed", screen("Recently viewed", [
    topbar("Recently viewed", back="Search"),
    items([{"title": L, "sub": "Summerlin · $6,000/mo · today", "href": "Listing", "lead": thumb("living")},
           {"title": "Quiet 2BR", "sub": "Henderson · $4,200/mo · yesterday", "href": "Listing", "lead": thumb("bedroom")},
           {"title": "Lake view 4BR", "sub": "Lake Las Vegas · $7,500/mo · Jan 18", "href": "Listing", "lead": thumb("pool")}]),
    button("Clear history", None, "ghost"),
], nav=NAV), "discover", "Athlete", "Homes looked at recently.", "P2",
    data="View history (on device)", states="Empty", perm="Own account")

add("SavedSearches", "Saved searches", screen("Saved searches", [
    topbar("Saved searches", back="Saved"),
    items([{"title": "Las Vegas · Feb to May", "sub": "Under $6,500 · gym · pets · 3 new", "right": toggle(True), "href": "SavedSearchAlert", "lead": iconbox("search", "accent")},
           {"title": "Phoenix · Mar onward", "sub": "2BR+ · near facility", "right": toggle(False), "href": "Search", "lead": iconbox("search")}]),
    p("Toggle alerts to hear when new homes match.", 12),
], nav=NAV), "discover", "Athlete", "Searches saved with alerts on or off.", "P2",
    data="Saved searches", states="Empty", perm="Own account")

add("SavedSearchAlert", "Saved search alert", screen("New matches", [
    topbar("3 new matches", back="SavedSearches"), p("Las Vegas · Feb to May · under $6,500"),
    items([{"title": "Canyon view 3BR", "sub": "Summerlin · $6,400/mo · new", "href": "Listing", "lead": thumb("exterior")},
           {"title": "Desert modern 2BR", "sub": "Henderson · $4,800/mo · new", "href": "Listing", "lead": thumb("kitchen")},
           {"title": "Quiet 2BR", "sub": "Henderson · dropped to $4,000/mo", "href": "Listing", "lead": thumb("bedroom")}]),
]), "discover", "Athlete", "Homes that newly match a saved search.", "P2",
    data="Matches", states="", perm="Own account")

add("ListingGallery", "Listing photos (unlocked)", screen("Photos", [
    topbar("Photos", back="Listing"), verified_badge(True, "Photos unlocked for verified athletes"),
    art("living", 200, 16, "Living room"), grid([art("kitchen", 100, 12, "Kitchen"), art("bedroom", 100, 12, "Bedroom"), art("gym", 100, 12, "Home gym"), art("bath", 100, 12, "Bath")], 2, 8),
    p("Illustrations stand in for real listing photos in this prototype.", 12),
]), "discover", "Athlete", "Full photo set once verified; locked state is Photos locked.", "P1",
    data="Listing photos", states="Locked (PhotosLocked), loading", perm="Verified athletes")
