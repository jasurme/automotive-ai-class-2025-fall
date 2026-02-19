# Lab 2 Linear Regression
import torch
import torch.nn as nn
from torch.autograd import Variable

torch.manual_seed(777) 

x_train = [[10], [9], [3], [2]]
y_train = [[90], [80], [50], [30]]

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


print("\n# Testing predictions for [3.5], [4], [5] hours:")
predicted = model(Variable(torch.Tensor([[3.5]])))
print(f"3.5 hours: {predicted.data.numpy()[0][0]:.1f}")
predicted = model(Variable(torch.Tensor([[4]])))
print(f"4 hours: {predicted.data.numpy()[0][0]:.1f}")
predicted = model(Variable(torch.Tensor([[5]])))
print(f"5 hours: {predicted.data.numpy()[0][0]:.1f}")

print(f"\nFinal model parameters:")
print(f"Weight (w): {model.weight.data.numpy()[0][0]:.2f}")
print(f"Bias (b): {model.bias.data.numpy()[0]:.2f}")