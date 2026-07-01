"""
SIGE-LAUTERT ERP
Gerenciador SQLite
"""

import sqlite3

from app.config import DATABASE_FILE, SCHEMA_FILE


class Database:

    def __init__(self):

        self.connection = None

    # -----------------------------------------------------

    def connect(self):

        if self.connection is None:

            self.connection = sqlite3.connect(DATABASE_FILE)

            self.connection.row_factory = sqlite3.Row

            self.create_database()

    # -----------------------------------------------------

    def create_database(self):

        cursor = self.connection.cursor()

        with open(SCHEMA_FILE, "r", encoding="utf-8") as arquivo:

            cursor.executescript(arquivo.read())

        self.connection.commit()

    # -----------------------------------------------------

    def cursor(self):

        return self.connection.cursor()

    # -----------------------------------------------------

    def commit(self):

        self.connection.commit()

    # -----------------------------------------------------

    def execute(self, sql, parametros=()):

        cur = self.cursor()

        cur.execute(sql, parametros)

        self.commit()

    # -----------------------------------------------------

    def execute_return_id(self, sql, parametros=()):

        cur = self.cursor()

        cur.execute(sql, parametros)

        self.commit()

        return cur.lastrowid

    # -----------------------------------------------------

    def query(self, sql, parametros=()):

        cur = self.cursor()

        cur.execute(sql, parametros)

        return cur.fetchall()

    # -----------------------------------------------------

    def query_one(self, sql, parametros=()):

        cur = self.cursor()

        cur.execute(sql, parametros)

        return cur.fetchone()

    # -----------------------------------------------------

    def close(self):

        if self.connection:

            self.connection.close()

            self.connection = None


def create_database():

    db = Database()

    db.connect()

    db.close()