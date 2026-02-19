import numpy as np
import torch
import torch.nn as nn
from torch.autograd import Variable


x_data = np.array([[1, 2], [2,3], [3,1], [4, 3], [5,3], [6, 2]], dtype=np.float32)
y_data = np.array([[0], [0], [0], [1], [1], [1]],dtype=np.float32 )

X = Variable(torch.from_numpy(x_data))
Y = Variable(torch.from_numpy(y_data))

linear = nn.Linear(2,1, bias=True)
sigmoid = nn.Sigmoid()
model = nn.Sequential(linear, sigmoid)
optimizer = nn.SGD(model.parameters(), lr=0.01)

for step in range(10001):
    optimizer.zero_grad()
    hypothesis = model(X)
    cost = -(Y*torch.log(hypothesis))





#multi classification into binary 0 and 1

