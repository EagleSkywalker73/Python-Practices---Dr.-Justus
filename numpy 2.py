"""import numpy as np
import matplotlib.pyplot as plt

x = np.array(["c1", "c2", "c3", "c4", "c5"])
y = np.array([80, 100, 62, 76, 92])

plt.xlabel("Courses")
plt.ylabel("Grades")
plt.plot(x, y)
plt.show()


plt.scatter(x, y)
plt.show()

mylabels = ["Bible", "Math", "Science", "History"]
plt.pie(y, labels=mylabels)
plt.show()"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# ============================================================
# DATA
# ============================================================
years = np.arange(2011, 2027)  # 2011 to 2026

crashes = np.array([
    9300, 9500, 9854, 10100, 10500,
    11100, 12154, 11664, 12309, 10433,
    12336, 12850, 13200, 13600, 14000,
    12900
])

data_type = [
    "Estimated", "Estimated", "Official reference", "Estimated", "Estimated",
    "Estimated", "Official", "Official", "Official", "Official",
    "Official", "Estimated", "Estimated", "Estimated", "Estimated",
    "Partial projection"
]

colors_map = {
    "Official": "#16a34a",
    "Official reference": "#0d9488",
    "Estimated": "#3b82f6",
    "Partial projection": "#f59e0b",
}
bar_colors = [colors_map[t] for t in data_type]

# ============================================================
# Trend line (linear regression, excluding 2026 partial data)
# ============================================================
slope, intercept = np.polyfit(years[:-1], crashes[:-1], 1)
trend = slope * years + intercept

# ============================================================
# Plot
# ============================================================
fig, ax = plt.subplots(figsize=(13, 7))

bars = ax.bar(years, crashes, color=bar_colors, alpha=0.9)
ax.plot(years, crashes, color="#1f2937", marker="o", linewidth=1.5)
ax.plot(years, trend, color="red", linestyle="--", linewidth=2,
        label=f"Trend 2011–2025 (+{slope:.0f} per year)")

# Value labels on top of each bar
for bar, value in zip(bars, crashes):
    ax.text(bar.get_x() + bar.get_width() / 2, value + 150,
            f"{value:,}", ha="center", va="bottom", fontsize=8)

# Mark the 2020 dip
idx_2020 = list(years).index(2020)
ax.annotate("2020 dip\n(pandemic)",
            xy=(2020, crashes[idx_2020]),
            xytext=(2020, crashes[idx_2020] - 2500),
            ha="center", fontsize=9,
            arrowprops=dict(arrowstyle="->", color="gray"))

ax.set_title("Traffic Crashes in Northwest Arkansas (2011–2026)",
             fontsize=15, fontweight="bold")
ax.set_xlabel("Year", fontsize=12)
ax.set_ylabel("Number of Crashes", fontsize=12)
ax.set_xticks(years)
ax.tick_params(axis="x", rotation=45)
ax.set_ylim(0, crashes.max() * 1.12)
ax.grid(axis="y", linestyle=":", alpha=0.6)

# Legend: data types + trend line
legend_items = [Patch(facecolor=c, label=t) for t, c in colors_map.items()]
trend_line = ax.get_lines()[-1]
ax.legend(handles=legend_items + [trend_line], loc="upper left")

plt.tight_layout()
plt.show()
