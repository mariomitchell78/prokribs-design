"""Registry of new V2 screens with product metadata used for the showcase and DESIGN_INVENTORY.md."""
S = {}

MODULES = {
    "auth": "Public and sign in", "onboard": "Registration and verification", "discover": "Property discovery",
    "booking": "Booking management", "finance": "Athlete financial center", "lease": "Leases and documents",
    "stay": "Living there", "maint": "Maintenance", "reloc": "Relocation", "host": "Host property management",
    "team": "Team housing portal", "admin": "Administration", "comms": "Notifications and support",
    "trust": "Privacy, trust and account", "protect": "Protection (proposed)", "states": "App states", "settings": "Account and settings", "demo": "Prototype tools",
}


def add(name, title, html, module, role, purpose, priority="P1", scope="Core", data="", states="", perm="", new=True):
    assert name not in S, name
    S[name] = dict(name=name, title=title, html=html, module=module, role=role, purpose=purpose, priority=priority,
                   scope=scope, data=data, states=states, perm=perm, new=new)
