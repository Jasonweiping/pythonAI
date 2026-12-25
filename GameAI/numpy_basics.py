import numpy as np

# Task 1
old_state = (3, 4, 4, 3, 1)
new_state = (3, 4, 4, 4, 1)
old_state_array = np.array(old_state)
new_state_array = np.array(new_state)
print(new_state_array - old_state_array)

# Task 2
array_matrix = np.array([
    (3, 4, 4, 3, -1),
    (3, 4, 4, 3, 1),
    (3, 4, 4, 5, -1)
    ])
print(array_matrix.shape)
print(array_matrix[:,3])
print(array_matrix[:,4])
print(array_matrix[:,3]+array_matrix[:,4])