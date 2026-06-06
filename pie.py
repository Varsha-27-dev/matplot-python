
import matplotlib.pyplot as plt

# ==============================
# Pie Chart Example
# ==============================

# Subjects
subjects = ["Physics","chemistry","botany","zoology","maths"]

# Students Count
students = [56,46,36,26,16]

# Colors for each slice
colors = ["purple","blue","green","red","pink"]

# Separate one slice
explode = [0,0,0.2,0,0]

# ==============================
# Title
# ==============================

# plt.title(
#     "Students Interested in Technologies",
#     fontsize=25,
#     family="arial",
#     fontweight="bold",
#     color="blue"
# )

# ==============================
# Pie Chart
# ==============================

plt.pie(
    students,               # Data
    labels=subjects,        # Names
    colors=colors,          # Slice Colors
    explode=explode,        # Highlight Slice
    autopct="%1.1f%%",      # Percentage
    shadow=True,            # Shadow Effect
    startangle=180          # Starting Position
)

# ==============================
# Legend
# ==============================

# plt.legend(title="Technologies")
plt.legend(
    title="subjects",
    loc="upper left",
    bbox_to_anchor=(1,1)
)

# ==============================
# Show Chart
# ==============================

plt.show()


# =========================================
# Pie Chart:
# Used to show percentage distribution
# of categories in a dataset.
#
# Example:
# Technologies chosen by students.
# =======