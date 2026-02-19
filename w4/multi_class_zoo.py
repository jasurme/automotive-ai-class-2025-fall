import torch 
import torch.nn as nn
from torch.autograd import Variable
torch.manual_seed(777)
import numpy as np

data = np.loadtxt('animalzoo.txt', delimiter=',', dtype=np.float32)

x_data = data[:, 0:-1]
y_data = data[:, [-1]]
print(f'shape: {x_data.shape,y_data.shap }')


nb_classes = 7

X = Variable(torch.from_numpy(x_data))
Y = Variable(torch.from_numpy(y_data))


