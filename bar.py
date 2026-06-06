# import matplotlib.pyplot as plt
import matplotlib.pyplot as plt

# ==============================
# Bar Chart Example
# ==============================

# Technologies
x = ["TNPSC","UPSC","SSC","NET","JEE"]

# Students Count
y = [50,67,86,97,78]

# Bar Colors
colors = ["YELLOW","BLACK","RED","BLUE","GRAY"]

# ==============================
# Figure Size
# ==============================

plt.figure(figsize=(8,8))    #(width, height)

# ==============================
# Title
# ==============================

plt.title(
    "Students Interested in education",
    fontsize=20,
    family="arial",
    fontweight="bold",
    color="red"
)

# ==============================
# X Axis Label
# ==============================

plt.xlabel(
    "education",
    fontsize=22,
    color="blue"
)

# ==============================
# Y Axis Label
# ==============================

plt.ylabel(
    "Students Count",
    fontsize=25,
    color="black"
)

# ==============================
# Bar Chart
# ==============================

plt.bar(
    x,y,
    color=colors,
    # width=0.5
)

# ==============================
# Grid
# ==============================

plt.grid(
    axis="y",
    linestyle="solid"
)

# ==============================
# Show Values on Top of Bars
# ==============================

for i in range(len(x)):
    plt.text(                  #plt.text(x_position, y_position, text)
        i,
        y[i]+1,
        y[i],
        ha="center",
        fontsize=13,
        fontweight="bold"
    )

# ==============================
# Show Chart
# ==============================

plt.show()


# =========================================
# Bar Chart:
# Used to compare categories of data
# using rectangular bars.
#
# Example:
# Technologies chosen by students.
# =========================================