from flask import Flask, render_template, abort
from charitydb import CharityDB
from charities import summarize, Ranking, by_growth, by_cost

app = Flask(__name__)
db = CharityDB()          # the facade: the only part of the database this app knows


def all_summaries():
    rows = []
    for bn, name in db.charities():
        rows.append(summarize(bn, name, db.returns(bn)))
    return rows


@app.route("/")
def index():
    board = Ranking(all_summaries(), by_growth)
    return render_template("ranking.html", title="Who is growing? Gifts 2022-24 vs 2017-19",
                           rows=board.ranked(), show="growth")


@app.route("/cost")
def cost():
    board = Ranking(all_summaries(), by_cost)
    return render_template("ranking.html", title="Cost to raise $1 of gifts, latest year",
                           rows=board.ranked(), show="cost")


@app.route("/charity/<bn>")
def charity(bn):
    name = db.name(bn)
    if name is None:
        abort(404)
    rows = []
    for year, gifts, fund in db.returns(bn):
        rows.append({"year": year, "gifts": gifts, "fundraising": fund, "cost": fund / gifts})
    return render_template("charity.html", name=name, bn=bn, rows=rows)
