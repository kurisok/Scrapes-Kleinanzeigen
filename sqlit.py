import sqlite3
import time
from config import logging


def _connection():
    try:
        db = sqlite3.connect("ebay.db", timeout=30)
        db.execute("PRAGMA journal_mode=WAL;")
        cursor = db.cursor()

        logging.info("Подключение к БД")

        return db, cursor

    except Exception:
        logging.exception(f"Ошибка к подключению к БД")

class database:
    def __init__(self):
        self.db, self.cursor = _connection()

    def creat_db(self):
        db = self.db
        cursor = self.cursor

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            url TEXT NOT NULL,
            titel TEXT NOT NULL,
            price TEXT,
            model TEXT,
            memorys TEXT,
            akku TEXT NOT NULL,
            state TEXT NOT NULL,
            aktual TINYINT DEFAULT 1
        )
        """)
        db.commit()

        logging.info(f"Создана БД")

    def get_info_db(self, id):
        cursor = self.cursor
        res = cursor.execute("SELECT id FROM products WHERE id = ?", (id,)).fetchone()

        logging.debug(f"{id}")

        return res

    def add_to_db(self, id, url, title, price, model, memory, akku, status):
        db = self.db
        cursor = self.cursor

        cursor.execute(
            "INSERT INTO products (id, url, titel, price, model, memorys, akku, state) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (id, url, title, price, model, memory, akku, status),
        )
        db.commit()

        logging.info(f"Объявление сохранено в БД: ID: {id}, URL: {url}, TITEL: {title}, PRICE: {price}, MODEL: {model}, MEMORYS: {memory}, AKKU: {akku}, state: {status}")

    def get_avg_price(self, model, memorys, akku):
        cursor = self.cursor

        price_avg = cursor.execute(
            "SELECT AVG(price) FROM products WHERE model = ? AND memorys = ? AND akku = ? AND state != ? AND state != ?",
            (model, memorys, akku, "False", "AI-ERROR",)
        ).fetchone()[0]

        logging.debug(f"Получена средняя цена: MODEL: {model}, MEMORYS: {memorys}, AKKU: {akku}, PRICE_AVG: {price_avg}")

        return price_avg

    def get_models_from_db(self):
        cursor = self.cursor

        models = cursor.execute(
            "SELECT DISTINCT model FROM products WHERE model IS NOT NULL"
        ).fetchall()

        res = [model[0] for model in models]

        logging.debug(f"Получены модели: MODELS: {res}")

        return res

    def get_something_from_db(self, model, thing):
        cursor = self.cursor

        items = cursor.execute(
            f"SELECT DISTINCT {thing} FROM products WHERE {thing} IS NOT NULL AND model = ?", (model,)
        ).fetchall()

        res = [item[0] for item in items]

        logging.debug(f"Получены {thing}: {thing.upper()}: {res}")

        return res

    def get_good_offers(self, model, memorys, akku, avg):
        cursor = self.cursor

        offers = cursor.execute(
            f"SELECT id, url, price FROM products WHERE model = ? AND memorys = ? AND akku = ? AND price < ? AND state != ? AND state != ? AND aktual = ?",
            (model, memorys, akku, avg, "False", "AI-ERROR", "1",)
        ).fetchall()

        logging.debug(f"Получены обявление: MODELS: {model}, MEMORYS: {memorys}, AKKU: {akku}, AVG: {avg}, OFFERS: {offers}")

        return offers

    def close(self):
        self.db = self.db.close()
        logging.info("Закрытие бд")