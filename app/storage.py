import json
import os
from typing import Optional, List, Dict
from datetime import datetime
import secrets
import string

DATA_FILE = "data.json"

def load_data() -> Dict[int, dict]:
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(data: Dict[int, dict]) -> None:
    # НИКАКИХ os.makedirs здесь не нужно для "data.json"
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, default=str, indent=2)

def generate_short_code() -> str:
    """Генерирует уникальный 7-символьный код из [a-zA-Z0-9]""" 
    chars = string.ascii_letters + string.digits
    while True:
        code = ''.join(secrets.choice(chars) for _ in range(7))
        if code not in load_data().values():  # Простая проверка уникальности
            return code

class URLStorage:
    def create(self, url: str) -> dict:
        data = load_data()
        url_id = max(data.keys(), default=0) + 1
        short_code = generate_short_code()
        now = datetime.utcnow()
        
        record = {
            "id": url_id,
            "url": str(url),
            "shortCode": short_code,
            "createdAt": now.isoformat(),
            "updatedAt": now.isoformat(),
            "accessCount": 0
        }
        data[url_id] = record
        save_data(data)
        return record

    def get(self, short_code: str) -> Optional[dict]:
        data = load_data()
        for record in data.values():
            if record["shortCode"] == short_code:
                record["accessCount"] += 1  # Инкремент счётчика
                record["updatedAt"] = datetime.utcnow().isoformat()
                save_data(data)
                return record
        return None

    def update(self, short_code: str, new_url: str) -> Optional[dict]:
        data = load_data()
        for record in data.values():
            if record["shortCode"] == short_code:
                record["url"] = str(new_url)
                record["updatedAt"] = datetime.utcnow().isoformat()
                save_data(data)
                return record
        return None

    def delete(self, short_code: str) -> bool:
        data = load_data()
        for url_id, record in list(data.items()):
            if record["shortCode"] == short_code:
                del data[url_id]
                save_data(data)
                return True
        return False

    def get_stats(self, short_code: str) -> Optional[dict]:
        data = load_data()
        for record in data.values():
            if record["shortCode"] == short_code:
                return record.copy()
        return None
