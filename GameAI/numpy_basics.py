import numpy as np

# Task 1
old_state = (3, 4, 4, 3, 1)
new_state = (3, 4, 4, 4, 1)
old_state_array = np.array(old_state)
new_state_array = np.array(new_state)
# print(new_state_array - old_state_array)

# Task 2
array_matrix = np.array([
    (3, 4, 4, 3, -1),
    (3, 4, 4, 3, 1),
    (3, 4, 4, 5, -1)
    ])
# print(array_matrix.shape)
# print(array_matrix[:,3])
# print(array_matrix[:,4])
# print(array_matrix[:,3]+array_matrix[:,4])

# Task 3
def neuron(inputs, weights, bias):
    return inputs @ weights + bias



inputs = np.array([4, 3])
weights1 = np.array([2, -5])
weights2 = np.array([-1, 3])
bias1 = 1
bias2 = 2

output_weights = np.array([2, -1])
output_bias = 3

result = np.array([neuron(inputs, weights1, bias1),neuron(inputs, weights2, bias2)])

hidden = np.maximum(result, 0)
print(neuron(hidden, output_weights, output_bias))