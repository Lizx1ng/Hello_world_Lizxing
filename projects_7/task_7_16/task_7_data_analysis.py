import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import Patch

# -----------------------------------------------------------------------------
# БЛОК 1: ПОДКЛЮЧЕНИЕ И ИЗВЛЕЧЕНИЕ ДАННЫХ
# -----------------------------------------------------------------------------
try:
    connection = psycopg2.connect(
        host="localhost",
        port="5435",
        user="postgres",
        password="student",
        database="student_task"
    )
    print("✓ Подключение установлено")

    # Запрос 1: средний балл и количество сдач по курсам
    df_courses = pd.read_sql("""
        SELECT
            c.course_name AS course,
            ROUND(AVG(e.grade)::numeric, 2) AS avg_grade,
            COUNT(e.enrollment_id) AS total_enrollments
        FROM enrollments e
        JOIN courses c ON e.course_id = c.course_id
        GROUP BY c.course_name
        ORDER BY avg_grade DESC
    """, connection)

    # Запрос 2: студенты по году поступления
    df_years = pd.read_sql("""
        SELECT
            enrollment_year AS year,
            COUNT(student_id) AS students
        FROM students
        GROUP BY enrollment_year
        ORDER BY enrollment_year
    """, connection)

    # Запрос 3: все оценки
    df_all = pd.read_sql("SELECT grade FROM enrollments", connection)

    # Запрос 4: аномалии — студенты без оценок
    df_missing = pd.read_sql("""
        SELECT
            s.first_name || ' ' || s.last_name AS student,
            s.enrollment_year
        FROM students s
        LEFT JOIN enrollments e ON s.student_id = e.student_id
        WHERE e.enrollment_id IS NULL
        ORDER BY s.enrollment_year, s.last_name
    """, connection)

    print(f"Курсов в выборке: {len(df_courses)}")
    print(f"Всего записей об оценках: {len(df_all)}")
    print(f"Студентов без оценок: {len(df_missing)}")

except Exception as error:
    print(f"Ошибка подключения: {error}")
    raise SystemExit
finally:
    connection.close()
    print("✓ Соединение закрыто\n")

# -----------------------------------------------------------------------------
# БЛОК 2: ПОДГОТОВКА ДАННЫХ
# -----------------------------------------------------------------------------
NAME_MAP = {
    "Основы программирования на Python": "Python",
    "Алгоритмы и структуры данных": "Алгоритмы",
    "Базы данных и SQL": "Базы данных",
    "Веб-разработка (Frontend)": "Frontend",
    "Администрирование Linux": "Linux",
    "Математический анализ": "Матанализ",
    "Дискретная математика": "Дискр. мат.",
    "Английский язык для IT": "Английский",
}
df_courses["short_name"] = df_courses["course"].map(NAME_MAP)

GRADE_THRESHOLD = 3.8
overall_avg = df_courses["avg_grade"].mean()
bar_colors = [
    "#d9534f" if g < GRADE_THRESHOLD else "#4a90d9"
    for g in df_courses["avg_grade"]
]
pie_labels = [
    f"{int(row.year)} ({row.students} чел.)"
    for row in df_years.itertuples()
]

# -----------------------------------------------------------------------------
# БЛОК 3: ПОСТРОЕНИЕ ГРАФИКОВ
# -----------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "grid.linestyle": "--",
    "figure.dpi": 130,
})

fig = plt.figure(figsize=(16, 10))
fig.suptitle("Анализ учебной базы данных", fontsize=15, fontweight="bold", y=1.01)

gs = gridspec.GridSpec(2, 3, figure=fig,
                       height_ratios=[5, 4],
                       width_ratios=[2, 1, 2],
                       hspace=0.45, wspace=0.35)

ax1 = fig.add_subplot(gs[0, 0:2])
ax2 = fig.add_subplot(gs[0, 2])
ax3 = fig.add_subplot(gs[1, 0])
ax4 = fig.add_subplot(gs[1, 1:3])

# ── ГРАФИК 1: горизонтальная столбчатая — средний балл по курсам ──
bars1 = ax1.barh(
    df_courses["short_name"],
    df_courses["avg_grade"],
    color=bar_colors,
    edgecolor="white",
    height=0.6,
)
for bar, val in zip(bars1, df_courses["avg_grade"]):
    ax1.text(
        bar.get_width() + 0.04,
        bar.get_y() + bar.get_height() / 2,
        f"{val:.2f}",
        va="center", fontsize=9,
    )

ax1.axvline(overall_avg, color="darkorange", linestyle="--",
            linewidth=1.3, label=f"Среднее: {overall_avg:.2f}")
ax1.set_xlim(2, 5.4)
ax1.set_xlabel("Средний балл")
ax1.set_title("Средний балл по курсам", fontweight="bold", pad=8)

legend_patches = [
    Patch(facecolor="#4a90d9", label=f"Норма (≥ {GRADE_THRESHOLD})"),
    Patch(facecolor="#d9534f", label="Ниже нормы"),
]
ax1.legend(handles=legend_patches, fontsize=8, loc="lower right")

# ── ГРАФИК 2: вертикальная столбчатая — количество сдач по курсам ──
bars2 = ax2.bar(
    df_courses["short_name"],
    df_courses["total_enrollments"],
    color="#5cb85c",
    edgecolor="white",
    width=0.6,
)
for bar in bars2:
    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.15,
        str(int(bar.get_height())),
        ha="center", fontsize=9,
    )

ax2.set_ylim(0, max(df_courses["total_enrollments"]) + 2.5)
ax2.set_ylabel("Количество сдач")
ax2.set_title("Количество сдач\nпо курсам", fontweight="bold", pad=8)
ax2.set_xticks(range(len(df_courses)))
ax2.set_xticklabels(df_courses["short_name"], rotation=40, ha="right", fontsize=8)

# ── ГРАФИК 3: круговая — студенты по году набора ──
pie_colors = ["#7b68ee", "#4a90d9", "#2ecc71"]
wedges, texts, autotexts = ax3.pie(
    df_years["students"],
    labels=None,
    autopct="%1.0f%%",
    colors=pie_colors,
    startangle=90,
    wedgeprops={"edgecolor": "white", "linewidth": 1.5},
    pctdistance=0.7,
)
for autotext in autotexts:
    autotext.set_fontsize(10)
    autotext.set_fontweight("bold")

ax3.set_title("Студенты\nпо году набора", fontweight="bold", pad=8)
ax3.legend(
    wedges, pie_labels,
    loc="lower center",
    bbox_to_anchor=(0.5, -0.22),
    fontsize=8,
    frameon=False,
)

# ── ГРАФИК 4: гистограмма распределения оценок ──
grade_counts = df_all["grade"].value_counts().sort_index()
bars4 = ax4.bar(
    grade_counts.index,
    grade_counts.values,
    color="#f0ad4e",
    edgecolor="white",
    width=0.5,
)
for bar, (grade, cnt) in zip(bars4, grade_counts.items()):
    ax4.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.3,
        f"{cnt} ({cnt / len(df_all) * 100:.0f}%)",
        ha="center", fontsize=9,
    )

median_grade = df_all["grade"].median()
ax4.axvline(median_grade, color="crimson", linestyle="--",
            linewidth=1.5, label=f"Медиана: {median_grade}")

if 2 in grade_counts.index:
    ax4.annotate(
        f"Аномалия:\n{grade_counts[2]} оценки «2»",
        xy=(2, grade_counts[2]),
        xytext=(2.4, grade_counts[2] + 4),
        arrowprops={"arrowstyle": "->", "color": "crimson"},
        fontsize=8, color="crimson",
    )

ax4.set_xticks([2, 3, 4, 5])
ax4.set_xlabel("Оценка")
ax4.set_ylabel("Количество записей")
ax4.set_title("Распределение оценок", fontweight="bold", pad=8)
ax4.legend(fontsize=8)

stats_text = (
    f"Всего оценок: {len(df_all)}\n"
    f"Среднее: {df_all['grade'].mean():.2f}\n"
    f"Ст. откл.: {df_all['grade'].std():.2f}"
)
ax4.text(0.97, 0.95, stats_text,
         transform=ax4.transAxes,
         va="top", ha="right", fontsize=8,
         bbox={"boxstyle": "round,pad=0.4", "facecolor": "lightyellow",
               "edgecolor": "lightgray", "alpha": 0.8})

fig.text(
    0.5, -0.03,
    f"⚠ Аномалия: {len(df_missing)} из {df_years['students'].sum()} студентов "
    "не имеют ни одной записи об успеваемости",
    ha="center", fontsize=9, color="#8b0000",
    bbox={"boxstyle": "round,pad=0.4", "facecolor": "#fff3f3",
          "edgecolor": "#d9534f"}
)

# -----------------------------------------------------------------------------
# БЛОК 4: СОХРАНЕНИЕ
# -----------------------------------------------------------------------------
OUTPUT_FILE = "student_charts.png"
plt.savefig(OUTPUT_FILE, bbox_inches="tight", dpi=150)
print(f"✓ График сохранён: {OUTPUT_FILE}")
plt.show()
