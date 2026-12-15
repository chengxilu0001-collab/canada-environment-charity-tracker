import os

BASE = os.path.dirname(os.path.abspath(__file__))


def read_charity(folder, filename):
    with open(os.path.join(BASE, folder, filename)) as file:
        name = file.readline().strip()
        years = []
        gifts = []
        fundraising = []
        for line in file:
            year, gift, fund = line.strip().split(",")
            years.append(int(year))
            gifts.append(int(gift))
            fundraising.append(int(fund))
    return name, years, gifts, fundraising


def build_library(folder="charitydata"):
    years = []
    gifts = {}
    fundraising = {}
    for filename in sorted(os.listdir(os.path.join(BASE, folder))):
        if not filename.endswith(".txt"):
            continue
        name, years, g, f = read_charity(folder, filename)
        gifts[name] = g
        fundraising[name] = f
    return years, gifts, fundraising


def average(values):
    return sum(values) / len(values)


def growth(values):
    first = average(values[:3])
    last = average(values[-3:])
    return (last - first) / first


def status(rate):
    if rate > 0.10:
        return "growing"
    elif rate < -0.10:
        return "declining"
    else:
        return "stalled"


def cost_per_dollar(gifts, fundraising, name, i):
    return fundraising[name][i] / gifts[name][i]


def summarize(bn, name, returns):
    """One charity's row for the ranking pages, from its (year, gifts, fundraising) rows."""
    gifts = []
    for year, gift, fund in returns:
        gifts.append(gift)
    latest_year, latest_gift, latest_fund = returns[-1]
    rate = growth(gifts)
    return {"bn": bn, "name": name, "growth": rate, "status": status(rate),
            "latest_year": latest_year, "cost": latest_fund / latest_gift}


# Pattern: Strategy (Meeting 7). A Ranking takes a rule, the way the club's
# Leaderboard took by_fastest: the same ranking code serves any rule.
class Ranking:

    def __init__(self, rows, rule):
        self.rows = rows
        self.rule = rule

    def ranked(self):
        return sorted(self.rows, key=self.rule)


def by_growth(row):
    return -row["growth"]


def by_cost(row):
    return row["cost"]


def year_rows(returns):
    """One charity's (year, gifts, fundraising) rows as lines for its page, with cost per dollar."""
    rows = []
    for year, gifts, fund in returns:
        rows.append({"year": year, "gifts": gifts,
                    "fundraising": fund, "cost": fund / gifts})
    return rows
