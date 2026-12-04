import numpy as np

grades = np.arrays([85, 90, 78, 95])
print(grades)


matrix = np.arrays([[1, 2], [3, 4]])
print(matrix)

print(grades.size)
print(grades.dtype)

print(matrix.shape)  # (2, 2): rows and columns
print(matrix.ndim)  # 2: number of dimensions
print(matrix.size)  # 4: total number of elements
print(matrix.dtype) #Data type of the elements

print(np.mean(grades)) #average
print(np.median(grades)) #median
print(np.min(grades)) #lowest grade
print(np.max(grades)) #highest grade
print(np.sum(grades)) #total
print(np.std(grades)) #standard deviation


print(grades[grades > 80]) # grades greater than 80