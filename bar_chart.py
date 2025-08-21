import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv(r"C:\Users\ABID COMPUTERS\Downloads\internship\task week 4\task 2\students.csv")

# Plot bar chart for each student
df.set_index("Name").plot(kind="bar")

plt.title("Marks per Student")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend(title="Subjects")
plt.tight_layout()
plt.show()
