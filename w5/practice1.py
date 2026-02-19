import numpy as np
import torch
from torch import nn
from torch.autograd import Variable





x_data = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=np.float32)
y_data = np.array([[0],[1], [1], [0]],dtype=np.float32 )


X = Variable(torch.from_numpu(x_data))
Y = Variable(torch.from_numpu(y_data))


linear1 = nn.Linear(2,2, bias=True)
linear2 = nn.Linear(2,1, bias=True)
sigmoid = nn.Sigmoid()
model = nn.Sequential(linear1,linear2, sigmoid)
optimizer = nn.SGD(model.parameters(), lr=0.1)

# for step in range(100001):


