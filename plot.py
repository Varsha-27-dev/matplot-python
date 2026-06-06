

import matplotlib.pyplot as plt

# ==============================
# Line Plot Example
# ==============================

# Years
x = [2003,2004,2005,2006,2007]

# Students Count
y = [25,35,45,55,65]

# ==============================
# Figure Size
# ==============================

plt.figure(figsize=(10,7))

# ==============================
# Title
# ==============================

plt.title(
    "Students grade Report",
    fontsize=25,
    family="arial",
    fontweight="bold",
    color="blue"
)

# ==============================
# X Axis Label
# ==============================

plt.xlabel(
    "Years",
    fontsize=20,
    color="black",
    fontweight="bold",
)


# ==============================
# Y Axis Label
# ==============================

plt.ylabel(
    "Students Count",
    fontsize=20,
    color="red",
    fontweight="bold",
)

# ==============================
# Line Plot
# ==============================

plt.plot(
    x,
    y,

    # Marker
    marker="*",

    # Marker Size
    markersize=15,

    # Marker Face Color
    markerfacecolor="blue",

    # Marker Edge Color
    markeredgecolor="black",

    # Line Style
    linestyle="solid",

    # Line Width
    linewidth=3,

    # Line Color
    color="yellow",

    # Label for Legend
    label="Students"
)

# ==============================
# Grid
# ==============================

plt.grid(
    # linestyle="dashed"
)

# ==============================
# Legend
# ==============================

plt.legend()

# ==============================
# Show Values
# ==============================

for i in range(len(x)):
    plt.text(                                    #plt.text(x_position, y_position, text)
        x[i],
        y[i] + 1,
        y[i],
        ha="center",
        fontsize=12,
        fontweight="bold"
    )

# ==============================
# Show Chart
# ==============================

plt.show()


# =========================================
# Line Plot:
# Used to show trends or changes
# over time using connected lines.
#
# Example:
# Students growth by year.
# ========================