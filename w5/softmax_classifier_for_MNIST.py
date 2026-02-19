import numpy as np
import torch
from torch import nn
from torchvision import datasets, transforms
from torch.autograd import Variable

lr = 0.001
epochs = 15
batch_size = 100


mnist_train = datasets.MNIST(root='MNIST_data/', 
                             train=True,
                             transform=transforms.ToTensor(),
                             download=True)



mnist_test = datasets.MNIST(root='MNIST_data/', 
                             train=False,
                             transform=transforms.ToTensor(),
                             download=True)

data_loader = torch.utils.data.DataLoader(dataset=mnist_train, batch_size=batch_size, shuffle=True)


linear1 = torch.nn.Linear(784, 256, bias=True)
linear2 = torch.nn.Linear(256, 256, bias=True)
linear3 = torch.nn.Linear(256, 10, bias=True)
relu = torch.nn.ReLU()

model  = torch.nn.Sequential(linear1, relu, linear2, relu, linear3)


criterion = torch.nn.CrossEntropyLoss()      #softmax
optimizer = torch.optim.Adam(model.parameters(), lr=lr)

# train my model
for epoch in range(epochs):
    avg_cost = 0
    total_batch = len(mnist_train) // batch_size

    for i, (batch_xs, batch_ys) in enumerate(data_loader):
        
        X = Variable(batch_xs.view(-1, 28 * 28))
        Y = Variable(batch_ys) 

        optimizer.zero_grad()
        hypothesis = model(X)
        cost = criterion(hypothesis, Y)
        cost.backward()
        optimizer.step()

        avg_cost += cost / total_batch

    print("[Epoch: {:>4}] cost = {:.9f}".format(epoch + 1, avg_cost.item()))

print("Learning Finished!")


X_test = Variable(mnist_test.data.view(-1, 28*28).float())
Y_test = Variable(mnist_test.targets)


prediction = model(X_test)
correct_pred = (torch.max(prediction.data,1)[1] == Y_test.data)

accuracy = correct_pred.float().mean()
print('Accurracy: ', accuracy)





