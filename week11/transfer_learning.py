from torchvision.transforms import transforms as t

#data preprocessing
datats = {
    "train": t.Compose([
        t.RandomHorizontalFlip(),
        t.RandomResizedCrop(224),
        t.ToTensor(),
        t.Normalize([0.5,0.5,0.5], [0.5,0.5,0.5])
    ]),
    "val":t.Compose([
        t.CenterCrop(224),
        t.ToTensor(),
         t.Normalize([0.5,0.5,0.5], [0.5,0.5,0.5])
    ])
}


import torchvision.models as models
from torch import nn

model = models.resnet50(pretrained=True)
nfltrs = model.fc.in_features
model.fc = nn.Linear(nfltrs,2)


