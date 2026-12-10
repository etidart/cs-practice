import os
from collections import defaultdict

import numpy as np
import matplotlib.pyplot as plt

from load_data import read_rows, MONTH_NAMES

HERE = os.path.dirname(os.path.abspath(__file__))
CHART_DIR = os.path.join(HERE, os.pardir, "charts")
PLOT_COLOR = "#2b6cb0"

def print_numpy_block(rows):
    values = np.array([r["views"] for r in rows])
    print("shape:", values.shape)
    print("mean:", values.mean(), "max:", values.max(), "min:", values.min())

    above_average = values[values > values.mean()]
    print("значений выше среднего:", len(above_average))

    table = np.array([[r["views"], r["likes"]] for r in rows])
    print("table.shape:", table.shape)
    print("table[:3, :2]:\n", table[:3, :2])

    engagement = np.array([r["engagement"] for r in rows])
    print("среднее вовлечение:", engagement.mean())
    return values

def plot_monthly(rows):
    month_sums = defaultdict(int)
    for r in rows:
        month_sums[r["month"]] += r["views"]
    months = sorted(m for m in month_sums if m in MONTH_NAMES)
    labels = [MONTH_NAMES[m] for m in months]
    sums = np.array([month_sums[m] for m in months])

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(labels, sums / 1e6, marker="o", color=PLOT_COLOR)
    ax.set_title("Просмотры видео в трендах по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Просмотры, млн")
    ax.grid(True, alpha=0.3)
    fig.savefig(os.path.join(CHART_DIR, "by_month.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

def wrap_label(text):
    return text.replace(" и ", " и\n")

def plot_category(rows):
    cat_sums = defaultdict(int)
    for r in rows:
        cat_sums[r["category"]] += r["views"]
    items = sorted(cat_sums.items(), key=lambda kv: kv[1], reverse=True)
    categories = [k for k, _ in items]
    values = np.array([v for _, v in items]) / 1e6
    labels = [wrap_label(c) for c in categories]

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(range(len(categories)), values, color=PLOT_COLOR)
    ax.set_ylim(bottom=0)
    ax.set_xticks(range(len(categories)))
    ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_title("Суммарные просмотры по категориям видео")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Просмотры, млн")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "by_category.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_histogram(values):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.hist(values, bins=60, color=PLOT_COLOR, edgecolor="white")
    ax.set_title("Распределение числа просмотров")
    ax.set_xlabel("Просмотры")
    ax.set_ylabel("Количество роликов")
    fig.savefig(os.path.join(CHART_DIR, "views_hist.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_scatter(rows):
    views = np.array([r["views"] for r in rows])
    likes = np.array([r["likes"] for r in rows])

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(views, likes, s=6, alpha=0.3, color=PLOT_COLOR)
    ax.set_title("Связь просмотров и лайков")
    ax.set_xlabel("Просмотры")
    ax.set_ylabel("Лайки")
    fig.savefig(os.path.join(CHART_DIR, "views_likes.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

os.makedirs(CHART_DIR, exist_ok=True)
rows = read_rows()

values = print_numpy_block(rows)

plot_monthly(rows)
plot_category(rows)
plot_histogram(values)
plot_scatter(rows)

print(f"Графики сохранены в {os.path.normpath(CHART_DIR)}")
