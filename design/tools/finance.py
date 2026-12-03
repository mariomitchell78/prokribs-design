"""Central demonstration finance model for ProKribs design screens.

Every money value on every screen comes from here, in integer cents, so the athlete,
host, team and admin views of a booking always agree. Demonstration logic only: the
backend becomes the source of truth for pricing, fees, taxes, balances and payouts.

Unresolved policies are flagged, never finalized:
- Proration of a final partial month (shown: daily rate = monthly x 12 / 365, rounded per period)
- Lodging tax treatment per state (shown: $0, 31+ night stays treated as exempt, to be confirmed per state)
- Guest fee 10% and host fee 10% come from the Internal Team PRD; the deposit is $500 (PRD default).
"""
from dataclasses import dataclass, field
from typing import List

GUEST_FEE_BPS = 1000   # 10%
HOST_FEE_BPS = 1000    # 10%
DEPOSIT = 50000        # $500.00


def pct(cents, bps):
    return (cents * bps + 5000) // 10000


def money(cents, always_cents=False):
    neg = cents < 0
    c = abs(cents)
    d, r = divmod(c, 100)
    s = f"${d:,}" + (f".{r:02d}" if (r or always_cents) else "")
    return ("-" if neg else "") + s


@dataclass
class Period:
    label: str          # "Feb 1 to Feb 28"
    due: str            # "Feb 1"
    rent: int
    partial_nights: int = 0

    @property
    def guest_fee(self):
        return pct(self.rent, GUEST_FEE_BPS)

    @property
    def host_fee(self):
        return pct(self.rent, HOST_FEE_BPS)

    @property
    def charge(self):
        return self.rent + self.guest_fee

    @property
    def payout(self):
        return self.rent - self.host_fee


@dataclass
class Booking:
    id: str
    athlete: str
    athlete_full: str
    team: str
    home: str
    area: str
    host: str
    monthly: int
    dates: str
    nights: int
    periods: List[Period] = field(default_factory=list)
    tax: int = 0

    @property
    def rent_total(self):
        return sum(p.rent for p in self.periods)

    @property
    def guest_fee_total(self):
        return sum(p.guest_fee for p in self.periods)

    @property
    def host_fee_total(self):
        return sum(p.host_fee for p in self.periods)

    @property
    def total_stay(self):
        return self.rent_total + self.guest_fee_total + self.tax + DEPOSIT

    @property
    def first(self):
        return self.periods[0]

    @property
    def due_today(self):
        return self.first.charge + DEPOSIT

    @property
    def recurring(self):
        return [p for p in self.periods[1:] if not p.partial_nights]

    @property
    def final_partial(self):
        last = self.periods[-1]
        return last if last.partial_nights else None

    @property
    def payout_total(self):
        return self.rent_total - self.host_fee_total

    def check(self):
        parts = self.due_today + sum(p.charge for p in self.recurring) + (self.final_partial.charge if self.final_partial else 0) + self.tax
        assert parts == self.total_stay, (self.id, parts, self.total_stay)
        return self


def prorate(monthly, nights):
    return (monthly * 12 * nights + 182) // 365


B1042 = Booking("PK-1042", "Marcus J.", "Marcus Johnson", "Las Vegas Sentinels", "Modern 3BR with home gym", "Summerlin, Las Vegas",
                "Dana R.", 600000, "Feb 1 to May 31, 2027", 120, [
                    Period("Feb 1 to Feb 28", "Feb 1", 600000), Period("Mar 1 to Mar 31", "Mar 1", 600000),
                    Period("Apr 1 to Apr 30", "Apr 1", 600000), Period("May 1 to May 31", "May 1", 600000)]).check()

B1057 = Booking("PK-1057", "Tyler W.", "Tyler Williams", "Las Vegas Sentinels", "Quiet 2BR townhome", "Henderson",
                "Dana R.", 420000, "Mar 10 to Jul 24, 2027", 136, [
                    Period("Mar 10 to Apr 9", "Mar 10", 420000), Period("Apr 10 to May 9", "Apr 10", 420000),
                    Period("May 10 to Jun 9", "May 10", 420000), Period("Jun 10 to Jul 9", "Jun 10", 420000),
                    Period("Jul 10 to Jul 24 (15 nights)", "Jul 10", prorate(420000, 15), 15)]).check()

B1063 = Booking("PK-1063", "Devin A.", "Devin Alvarez", "Las Vegas Sentinels", "Lake view 4BR", "Summerlin, Las Vegas",
                "Chris P.", 750000, "Feb 1 to Apr 30, 2027", 89, [
                    Period("Feb 1 to Feb 28", "Feb 1", 750000), Period("Mar 1 to Mar 31", "Mar 1", 750000),
                    Period("Apr 1 to Apr 30", "Apr 1", 750000)]).check()

BOOKINGS = {b.id: b for b in (B1042, B1057, B1063)}


def summary_lines(b: Booking, view="athlete"):
    """Rows for the reusable financial summary. view: athlete | host | team | admin"""
    if view == "host":
        rows = [("Total booking value", money(b.rent_total)), (f"Host fee (10%)", money(-b.host_fee_total)),
                ("Expected payout", money(b.payout_total)), ("First payout", money(b.first.payout) + " · 24 h after move-in"),
                ("Monthly payout", money(b.periods[1].payout) if len(b.periods) > 1 else "")]
        if b.final_partial:
            rows.append(("Final partial payout", money(b.final_partial.payout)))
        return rows
    rows = [("Monthly rent", money(b.monthly)), ("First-period rent", money(b.first.rent)),
            ("Guest service fee (10%)", money(b.first.guest_fee) + " / period"),
            ("Taxes", "$0 · 31+ night exemption, confirm per state"), ("Security deposit (refundable)", money(DEPOSIT)),
            ("Amount due today", money(b.due_today)),
            ("Recurring payments", f"{len(b.recurring)} x {money(b.recurring[0].charge)}" if b.recurring else "None"),
            ("Final partial payment", money(b.final_partial.charge, True) + f" ({b.final_partial.partial_nights} nights)" if b.final_partial else "None, stay ends on a full period"),
            ("Total stay cost", money(b.total_stay))]
    return rows


if __name__ == "__main__":
    for b in BOOKINGS.values():
        print(b.id, "total", money(b.total_stay, True), "due today", money(b.due_today), "payout", money(b.payout_total, True))
        for r in summary_lines(b):
            print("   ", r)
