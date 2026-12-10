import csv
import os

from analysis import build_answers

CATEGORY_NAMES = {
    "1": "Кино и анимация",
    "10": "Музыка",
    "15": "Животные",
    "17": "Спорт",
    "19": "Путешествия",
    "2": "Транспорт",
    "20": "Игры",
    "22": "Люди и блоги",
    "23": "Комедия",
    "24": "Развлечения",
    "25": "Новости и политика",
    "26": "Хобби и стиль",
    "27": "Образование",
    "28": "Наука и техника",
    "29": "Вне категории",
    "30": "Фильмы",
    "43": "Шоу",
}

MONTH_NAMES = {
    "01": "янв",
    "02": "фев",
    "03": "мар",
    "04": "апр",
    "05": "май",
    "06": "июн",
    "07": "июл",
    "08": "авг",
    "09": "сен",
    "10": "окт",
    "11": "ноя",
    "12": "дек",
}

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, os.pardir, "data", "source.csv")
ANSWERS_PATH = os.path.join(HERE, os.pardir, "results", "answers.txt")

def parse_month(raw):
    return raw.split(".")[2]

def read_rows(path=SOURCE_PATH):
    rows = []
    with open(path, "r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.DictReader(f)
        for raw in reader:
            try:
                views = int(raw["views"])
                likes = int(raw["likes"])
                comments = int(raw["comment_count"])
            except (ValueError, KeyError):
                continue
            if views <= 0:
                continue

            month = parse_month(raw["trending_date"])
            category_id = raw["category_id"].strip()
            rows.append(
                {
                    "category": CATEGORY_NAMES.get(category_id, "Другое"),
                    "month": month,
                    "views": views,
                    "likes": likes,
                    "engagement": likes + comments,
                }
            )
    return rows

rows = read_rows()
lines = build_answers(rows, MONTH_NAMES)
text = "\n".join(lines)

print(text)

os.makedirs(os.path.dirname(ANSWERS_PATH), exist_ok=True)
with open(ANSWERS_PATH, "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(f"\nОтветы сохранены в {os.path.normpath(ANSWERS_PATH)}")
