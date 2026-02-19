import torch 
import torch.nn as nn
from torch.autograd import Variable
torch.manual_seed(777)
import torchvision
import numpy as np

learning_rate = 0.001
training_epochs = 3
batch_size = 64

mnist_train = torchvision.datasets.MNIST(root='MNIST_data/', train=True, transform=torchvision.transforms.ToTensor(), download=True)

mnist_test = torchvision.datasets.MNIST(root='MNIST_data/', train=False, transform=torchvision.transforms.ToTensor(), download=True)

data_loader = torch.utils.data.DataLoader(dataset=mnist_train, batch_size=batch_size, shuffle=True)

class Net(nn.Module):
    def __init__(self):
        super(Net, self).__init__()
        self.fc1 = nn.Linear(784, 512)
        self.fc2 = nn.Linear(512, 256)
        self.fc3 = nn.Linear(256, 10)
        self.relu = nn.ReLU()
        
    def forward(self, x):
   
        x = x.view(-1, 28 * 28)
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x) 
        return x


model = Net()

criterion = nn.CrossEntropyLoss() 
optimizer = torch.optim.SGD(model.parameters(), lr=learning_rate)


for epoch in range(training_epochs):
    avg_cost = 0
    total_batch = len(mnist_train) // batch_size
    print(f'total batches: {total_batch}')

    for i, (batch_xs, batch_ys) in enumerate(data_loader):
        X = Variable(batch_xs.view(-1, 28*28))
        Y = Variable(batch_ys)

        optimizer.zero_grad()
        hypothesis = model(X)
        cost = criterion(hypothesis, Y)
        cost.backward()
        optimizer.step()

        avg_cost += cost / total_batch
    
    print(f"[Epoch: {epoch+1:4d}] cost = {avg_cost:.9f}")


print("Learning/Training finished! Ureee!!!")

X_test = Variable(mnist_test.test_data.view(-1, 28*28).float())
Y_test = Variable(mnist_test.test_labels)

prediction = model(X_test)
correct_prediction = (torch.max(prediction.data, 1)[1] == Y_test.data)
accuracy = correct_prediction.float().mean()
print(f'Accuracy: {accuracy}')


print('\n\n\n-' * 30)
print('Testing with my own image...')

image_path = '7_test.png'




