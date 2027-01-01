import torch

def predict(x, weight, bias=0):
    return x*weight+bias
def loss(prediction, target):
    return (prediction - target)**2

x = 2.0
weight = 1.0
autograd_value = torch.tensor(weight, requires_grad=True)
target = 6
learning_rate = 0.01

autograd_value_grad = None
for episode in range(100):
    if autograd_value_grad is not None:
        autograd_value.grad.zero_()
    prediction = predict(x, autograd_value)
    loss_value = loss(prediction, target)
    loss_value.backward()
    autograd_value_grad = autograd_value.grad
    with torch.no_grad():
        autograd_value -= learning_rate * autograd_value_grad
    if episode % 10 == 0:
        print("权重:", autograd_value, "损失:", loss_value, "梯度:", autograd_value_grad)

print("最终权重:", autograd_value, "损失:", loss_value, "梯度:", autograd_value_grad)






