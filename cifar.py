import torch
import torch.nn as nn
import torchvision
import torchvision.transforms as transforms
from torch.autograd import Variable
import random

learning_rate = 0.001
training_epochs = 20
batch_size = 100
keepout = 0.7

transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))
])

cifar_train = torchvision.datasets.CIFAR10(root='./CIFAR10_data/',
                                           train=True,
                                           transform=transform,
                                           download=True)

cifar_test = torchvision.datasets.CIFAR10(root='./CIFAR10_data/',
                                          train=False,
                                          transform=transform,
                                          download=True)

data_loader = torch.utils.data.DataLoader(dataset=cifar_train,
                                          batch_size=batch_size,
                                          shuffle=True)

classes = ('plane', 'car', 'bird', 'cat', 'deer', 
           'dog', 'frog', 'horse', 'ship', 'truck')
# 3(channels) * 32*32  = 3072
linear1 = nn.Linear(3072, 1024, bias=True)
linear2 = nn.Linear(1024, 512, bias=True)
linear3 = nn.Linear(512, 256, bias=True)
linear4 = nn.Linear(256, 128, bias=True)
linear5 = nn.Linear(128, 10, bias=True)
relu = nn.ReLU()
dropout = nn.Dropout(p=1-keepout)

nn.init.xavier_uniform_(linear1.weight)
nn.init.xavier_uniform_(linear2.weight)
nn.init.xavier_uniform_(linear3.weight)
nn.init.xavier_uniform_(linear4.weight)
nn.init.xavier_uniform_(linear5.weight)

model = nn.Sequential(linear1, relu, dropout,
                     linear2, relu, dropout,
                     linear3, relu, dropout,
                     linear4, relu, dropout,
                     linear5)

criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)

print("Training started...")
for epoch in range(training_epochs):
    model.train()
    avg_cost = 0
    total_batch = len(cifar_train) // batch_size
    
    for i, (batch_xs, batch_ys) in enumerate(data_loader):
        X = Variable(batch_xs.view(-1, 32 * 32 * 3))
        Y = Variable(batch_ys)
        
        optimizer.zero_grad()
        hypothesis = model(X)
        cost = criterion(hypothesis, Y)
        cost.backward()
        optimizer.step()
        
        avg_cost += cost / total_batch
    
    print("[Epoch: {:>4}] cost = {:.9f}".format(epoch + 1, avg_cost.item()))

print('Learning finished!')

model.eval()
with torch.no_grad():
    X_test = torch.FloatTensor(cifar_test.data).reshape(-1, 32 * 32 * 3) / 255.0
    X_test = (X_test - 0.5) / 0.5
    Y_test = torch.LongTensor(cifar_test.targets)

    prediction = model(X_test)
    correct_prediction = (torch.max(prediction, 1)[1] == Y_test)
    accuracy = correct_prediction.float().mean()

print('Accuracy:', accuracy.item())

r = random.randint(0, len(cifar_test) - 1)
image, label = cifar_test[r]

X_single_data = image.view(-1, 32 * 32 * 3)

model.eval()
with torch.no_grad():
    single_prediction = model(X_single_data)
    predicted_label = torch.argmax(single_prediction, 1).item()

print("Label:", classes[label])
print("Prediction:", classes[predicted_label])