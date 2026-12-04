""""import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("grades.csv", delimiter=",", skiprows=1, dtype=str)

courses = data [:, 0]
grades = data [:, 1].astype(float)

plt.scatter(courses, grades)

plt.show()"""""

import panda as pd

mydata = pd.read_csv("cars":["BMW", "AUDI", "HIGLANDER"],
"prize": [100000, 200000, 300000],)