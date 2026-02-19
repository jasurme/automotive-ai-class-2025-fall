import torch
import torch.nn as nn

torch.manual_seed(777)

x_train = [[3], [4.5], [5.5], [6.5], [7.5], [8.5], [8], [9], [9.5], [10]]
y_train = [[8.49], [11.93], [16.18], [18.08], [21.45], [24.35], [21.24], [24.84], [25.94], [26.02]]


X = torch.FloatTensor(x_train)
Y = torch.FloatTensor(y_train)

model = nn.Linear(1,1,bias=1)

loss = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

for i in range(2001):
    optimizer.zero_grad()

    pred = model(X)

    cost = loss(pred, Y)

    

    cost.backward()
    optimizer.step()


    if i % 20 == 0:
        print(f"step: {i:.4d} | loss: {cost.item():.4f}")


data_loader = torch.utils.data.DataLoader(dataset=train_data, batch_size=32, shuffle=True)
cost = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
epochs = 100
for epoch in range(epochs+1):
    optimizer.zero_grad()
    pred = model(X)
    loss(pred, Y)
    cost.backward()
    optimizer.step()

model.eval()

with torch.no_grad():
    
