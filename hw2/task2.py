# Lab 2 Linear Regression - Problem 2
import torch
import torch.nn as nn
from torch.autograd import Variable

torch.manual_seed(777) 


x_train = [[3], [4.5], [5.5], [6.5], [7.5], [8.5], [8], [9], [9.5], [10]]
y_train = [[8.49], [11.93], [16.18], [18.08], [21.45], [24.35], [21.24], [24.84], [25.94], [26.02]]

X = Variable(torch.Tensor(x_train))
Y = Variable(torch.Tensor(y_train))


model = nn.Linear(1, 1, bias=True)

criterion = nn.MSELoss()

optimizer = torch.optim.SGD(model.parameters(), lr=0.01)


for step in range(2001):
    optimizer.zero_grad()
    hypothesis = model(X)
    cost = criterion(hypothesis, Y)
    cost.backward()
    optimizer.step()
    
    if step % 20 == 0:
        print(step, cost.data.numpy(), model.weight.data.numpy(),
              model.bias.data.numpy())


print(f"\nFinal model parameters:")
print(f"Weight (w): {model.weight.data.numpy()[0][0]:.4f}")
print(f"Bias (b): {model.bias.data.numpy()[0]:.4f}")


w = model.weight.data.numpy()[0][0]
b = model.bias.data.numpy()[0]
print(f"\nLinear regression equation: y = {w:.4f}x + {b:.4f}")


print(f"\nTest...")
test_x = Variable(torch.Tensor([[3], [7.5]]))
predicted = model(test_x)
print(f"x=3: predicted = {predicted.data.numpy()[0][0]:.2f}, actual = 8.49")
print(f"x=7.5: predicted = {predicted.data.numpy()[1][0]:.2f}, actual = 21.45")