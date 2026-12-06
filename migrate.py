"""Move charitydata/ into the database, once:  python migrate.py"""
import os
from charities import read_charity
from charitydb import BASE, CharityDB

db = CharityDB()
folder = os.path.join(BASE, "charitydata")
for filename in sorted(os.listdir(folder)):
    if not filename.endswith(".txt"):
        continue
    bn = filename[:-4]
    name, years, gifts, fundraising = read_charity("charitydata", filename)
    db.add_charity(bn, name)
    for i in range(len(years)):
        db.add_return(bn, years[i], gifts[i], fundraising[i])

print(len(db.charities()), "charities in the database")