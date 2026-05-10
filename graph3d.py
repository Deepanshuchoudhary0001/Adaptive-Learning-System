import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/student_data.csv")

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

x = data["Math"]
y = data["Science"]
z = data["English"]

ax.scatter(x, y, z)

ax.set_xlabel("Math Marks")
ax.set_ylabel("Science Marks")
ax.set_zlabel("English Marks")

plt.title("3D Student Performance Visualization")

plt.show()