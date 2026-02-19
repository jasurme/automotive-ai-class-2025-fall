import torch as t
from torch import nn
y = t.randn(20,10, requires_grad=True)
x = t.randn(1,10)


train = 12
test = 13


l1 = nn.Linear(784, 512, bias=True)
l2 = nn.Linear(512, 512, bias=True)
l3 = nn.Linear(512, 256, bias=True)
l4 = nn.Linear(256, 256, bias=True)
l5 = nn.Linear(256, 10, bias=True)
relu = nn.ReLU()

nn.init.xavier_uniform(l1.weight)
nn.init.xavier_uniform(l2.weight)
nn.init.xavier_uniform(l3.weight)
nn.init.xavier_uniform(l4.weight)
dropout = nn.Dropout(p=0.3)
model = nn.Sequential(l1, relu, dropout,  l2, relu, dropout, l3, relu, dropout, l4, relu,  dropout,l5)

loss = nn.CrossEntropyLoss()
otpimzer = t.optim.Adam(model.parameters(), lr=0.01)


for epoch in range(10001):
    otpimzer.zero_grad()
    pred = model(x)
    lossnow = loss(pred, y)
    lossnow.backward()
    otpimzer.step()

    avgcost += lossnow / total_batch
