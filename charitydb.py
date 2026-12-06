import os
import sqlite3

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "charities.sqlite3")


class UseDatabase:
    """with UseDatabase(path) as cursor: connects, then commits and closes (from Pset 9)."""

    def __init__(self, path):
        self.path = path

    def __enter__(self):
        self.conn = sqlite3.connect(self.path)
        self.cursor = self.conn.cursor()
        return self.cursor

    def __exit__(self, exc_type, exc_value, traceback):
        self.conn.commit()
        self.cursor.close()
        self.conn.close()


# Pattern: Facade (Meeting 10). CharityDB is the app's one door to the database;
# every SQL statement in the app lives in this class.
class CharityDB:

    def __init__(self, path=DB):
        self.path = path
        with UseDatabase(self.path) as cursor:
            cursor.execute("""create table if not exists charities (
                bn text primary key,
                name text not null
            )""")
            cursor.execute("""create table if not exists returns (
                bn text not null,
                year integer not null,
                gifts integer not null,
                fundraising integer not null,
                primary key (bn, year)
            )""")

    def add_charity(self, bn, name):
        with UseDatabase(self.path) as cursor:
            cursor.execute("insert or replace into charities (bn, name) values (?, ?)",
                           (bn, name))

    def add_return(self, bn, year, gifts, fundraising):
        with UseDatabase(self.path) as cursor:
            cursor.execute("insert or replace into returns (bn, year, gifts, fundraising) values (?, ?, ?, ?)",
                           (bn, year, gifts, fundraising))

    def charities(self):
        """Every charity as (bn, name), sorted by name."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("select bn, name from charities order by name")
            return cursor.fetchall()

    def name(self, bn):
        """One charity's name, or None if the BN is not in the database."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("select name from charities where bn = ?", (bn,))
            row = cursor.fetchone()
        if row:
            return row[0]
        return None

    def returns(self, bn):
        """One charity's years as (year, gifts, fundraising), oldest first."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("select year, gifts, fundraising from returns where bn = ? order by year",
                           (bn,))
            return cursor.fetchall()