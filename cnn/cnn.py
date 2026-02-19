import torch, torch.nn as nn

class CNN(nn.Module):
    def __init__(self):
        super().__init__(self)
        self.layer1 = nn.Sequential(
             nn.Conv2d(1,32,kernel_size=3, padding=1),
             nn.ReLU,
             nn.MaxPool2d(kernel_size=3,stride=2)
         )
        
        self.layer2 = nn.Sequential(
            nn.Conv2d(32,64,kernel_size=3,  padding=1),
            nn.ReLU,
            nn.MaxPool2d(kernel_size=3,stride=2)
        )

        self.fc = nn.Linear(7*7*64, 10, bias=True)
        nn.init.xavier_uniform(self.fc.weight)


model = CNN()

lossfn = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(model.parameters(), lr=0.001)


ypred
loss - loss(rped, y)
optim.zerograd
loss.backward # everything happens there
otpim.step()
å
