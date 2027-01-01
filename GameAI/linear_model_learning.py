import numpy as np


def predict(x, weight, bias=0):
    return x@weight+bias
def loss(prediction, target):
    return np.mean((prediction - target)**2)



weight = 0.0
bias = 0.0
learning_rate = 0.1

for episode in range (100):
    inputs = np.array([-2, -1, 0, 1, 2])
    targets = np.array([-4, -1, 2, 5, 8])


    predictions = predict(inputs, weight, bias)
    loss_value = loss(predictions, targets)

    error = predictions - targets
    gradient_w = np.mean(2 * inputs * error)
    gradient_b = np.mean(2 * error)
    # if episode % 10 == 0:
        # print(episode, weight, bias, loss_value)
    weight = weight - learning_rate * gradient_w
    bias = bias - learning_rate * gradient_b

test_inputs = np.array([-4, 3, 5])
print(predict(test_inputs, weight, bias))