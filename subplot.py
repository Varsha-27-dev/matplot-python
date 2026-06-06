
import matplotlib.pyplot as plt

# =====================================
# Data
# =====================================

x = [1,2,3,4,5]

# =====================================
# Create 2 Rows and 2 Columns
# =====================================

figure, axes = plt.subplots(2,2,
                            figsize=(10,8))

# =====================================
# First Plot
# =====================================

axes[0,0].plot(
    x,
    [i*2 for i in x],
    color="red",
    marker="o"
)

axes[0,0].set_title("x * 2")

# =====================================
# Second Plot
# =====================================

axes[0,1].plot(
    x,
    [i**2 for i in x],
    color="blue",
    marker="o"
)

axes[0,1].set_title("x ** 2")

# =====================================
# Third Plot
# =====================================

axes[1,0].plot(
    x,
    [i**3 for i in x],
    color="green",
    marker="o"
)

axes[1,0].set_title("x ** 3")

# =====================================
# Fourth Plot
# =====================================

axes[1,1].bar(
    x,
    [i**4 for i in x],
    # color="orange",
    # marker="o"
)

axes[1,1].set_title("x ** 4")

# =====================================
# Space Adjustment
# =====================================

plt.tight_layout()

# =====================================
# Show All Plots
# =====================================

plt.show()