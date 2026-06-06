
import matplotlib.pyplot as plt

# ==============================
# Histogram Example
# ==============================

# Students Marks
marks = [35,40,45,50,55,60,65,70,75,80,85,90,95]

# ==============================
# Figure Size
# ==============================

plt.figure(figsize=(10,7))

# ==============================
# Title
# ==============================

plt.title(
    "Students Marks Distribution",
    fontsize=25,
    family="arial",
    fontweight="bold",
    color="blue"
)

# ==============================
# X Axis Label
# ==============================

plt.xlabel(
    "Marks",
    fontsize=20,
    color="red"
)

# ==============================
# Y Axis Label
# ==============================

plt.ylabel(
    "Number of Students",
    fontsize=20,
    color="green"
)

# ==============================
# Histogram
# ==============================

plt.hist(
    marks,

    # Number of Groups
    bins=10,

    # Bar Color
    color="orange",

    # Border Color
    edgecolor="black"
)

# ==============================
# Grid
# ==============================

plt.grid(
    linestyle="dashed"
)

# ==============================
# Show Chart
# ==============================

plt.show()


# =========================================
# Histogram:
# Used to show frequency distribution
# of continuous numerical data.
#
# Example:
# Distribution of students marks.
# ============================