
import matplotlib.pyplot as plt

# ==============================
# Scatter Chart Example
# ==============================

# Class A Data
x1 = [1,2,3,4,5]   # Hours Studied
y1 = [35,45,50,65,80]   # Marks

# Class B Data
x2 = [1,2,3,4,5]
y2 = [30,40,55,60,75]

# ==============================
# Title
# ==============================

plt.title(
    "Students Performance",
    fontsize=25,
    family="arial",
    fontweight="bold",
    color="blue"
)

# ==============================
# X Axis Label
# ==============================

plt.xlabel(
    "Hours Studied",
    fontsize=20,
    color="red"
)

# ==============================
# Y Axis Label
# ==============================

plt.ylabel(
    "Marks",
    fontsize=20,
    color="green"
)

# ==============================
# Scatter Plot for Class A
# ==============================

plt.scatter(
    x1,
    y1,
    color="red",
    s=200,          # size of dots
    marker="o",
    label="Class A"
)

# ==============================
# Scatter Plot for Class B
# ==============================

plt.scatter(
    x2,
    y2,
    color="blue",
    s=200,
    marker="*",
    label="Class B"
)

# ==============================
# Grid
# ==============================

plt.grid(
    # linestyle="dashed",
    linewidth=1
)

# ==============================
# Legend
# ==============================

plt.legend()

# ==============================
# Show Chart
# ==============================

plt.show()


# =========================================
# Scatter Chart:
# Used to show relationship between 2 values
# Example:
# Hours Studied vs Marks
# =======