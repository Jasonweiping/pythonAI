def predict(x, weight):
    return x*weight
def loss(prediction, target):
    return(prediction-target)**2
def train(weight=3, step_size=0.1, x=2, target=6):
    for i in range(20):
        prediction = predict(x, weight)
        prediction_plus = predict(x, weight + step_size)
        prediction_less = predict(x, weight - step_size)
        loss_value = loss(prediction, target)
        loss_value_plus = loss(prediction_plus, target)
        loss_value_less = loss(prediction_less, target)
        loss_new = min(loss_value, loss_value_plus, loss_value_less)
        if loss_new == loss_value:
            print("最终本轮的权重:", weight, "损失:", loss_value)
            break
        elif loss_new == loss_value_plus:
            weight += step_size
        elif loss_new == loss_value_less:
            weight -= step_size
        print("本轮的权重:", weight, "损失:", loss_value)
train(5, 0.5)
train(0, 0.5)
train(5, 0.7)