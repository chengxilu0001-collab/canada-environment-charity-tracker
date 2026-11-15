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
