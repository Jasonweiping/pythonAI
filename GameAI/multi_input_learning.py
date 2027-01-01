import numpy as np


def predict(x, weight, bias):
    return x@weight+bias
def loss(prediction, target):
    return np.mean((prediction - target)**2)

inputs = np.array([
    [-1, -1],
    [-1,  1],
    [ 1, -1],
    [ 1,  1],
    [ 0,  0]
])
targets = np.array([0, -4, 6, 2, 1])
weights = np.array([0.0, 0.0])
bias = 0.0
learning_rate = 0.1




for episode in range (100):

    prediction = predict(inputs, weights, bias)
    loss_value = loss(prediction, targets)
    error = prediction - targets

    # gradient_w1 = np.mean(2 * inputs[:,0] * error)
    # gradient_w2 = np.mean(2 * inputs[:,1] * error)
    # gradients = np.array([gradient_w1, gradient_w2])
    inputs_T = inputs.T
    gradients = 2*inputs_T@error
    gradients = gradients/len(inputs)
    gradient_b = np.mean(2 * error)
    weights = weights - learning_rate * gradients
    bias = bias - learning_rate * gradient_b

print("权重:", weights, "偏:", bias)
test_inputs = np.array([
    [2, 3],
    [-3, 4],
    [5, -2]
])
print(predict(test_inputs, weights, bias))