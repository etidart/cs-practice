from collections import defaultdict

def fmt_int(value):
    return f"{int(round(value)):,}".replace(",", " ")

def count_rows(rows):
    return len(rows)

def total(rows, field):
    return sum(r[field] for r in rows)

def average(rows, field):
    if not rows:
        return 0.0
    return total(rows, field) / len(rows)

def sum_by(rows, key, field):
    result = defaultdict(int)
    for r in rows:
        result[r[key]] += r[field]
    return dict(result)

def top_category(sums):
    return max(sums.items(), key=lambda item: item[1])

def answer_row_count(rows):
    return f"Строк в файле: {fmt_int(count_rows(rows))}"

def answer_views_total(rows):
    return (
        f"Суммарные просмотры: {fmt_int(total(rows, 'views'))}, "
        f"среднее: {fmt_int(average(rows, 'views'))}"
    )

def answer_top_category(rows):
    name, views = top_category(sum_by(rows, "category", "views"))
    return f"Самая просматриваемая категория: {name} ({fmt_int(views)} просмотров)"
