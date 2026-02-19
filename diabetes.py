import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np

xy = np.loadtxt('diabetes.txt', delimiter=',', dtype=np.float32)
x_data = xy[:, 0:-1]
y_data = xy[:, [-1]]

splits = [(0.5, 0.5), (0.7, 0.3), (0.8, 0.2)]

for train_ratio, test_ratio in splits:
    print(f"training set : testing set = {int(train_ratio*100)}:{int(test_ratio*100)}")
    print(f"{'='*50}")
      
    total_samples = len(x_data)
    train_size = int(total_samples * train_ratio)
    
    x_train = x_data[:train_size]
    y_train = y_data[:train_size]
    x_test = x_data[train_size:]
    y_test = y_data[train_size:]
    
    X_train = torch.FloatTensor(x_train)
    Y_train = torch.FloatTensor(y_train)
    X_test = torch.FloatTensor(x_test)
    Y_test = torch.FloatTensor(y_test)
    
    linear = nn.Linear(x_train.shape[1], 1, bias=True)
    sigmoid = nn.Sigmoid()
    model = nn.Sequential(linear, sigmoid)
    
    optimizer = optim.SGD(model.parameters(), lr=0.01)
    
    for step in range(10001):
        optimizer.zero_grad()
        hypothesis = model(X_train)
        
        cost = -(Y_train * torch.log(hypothesis) + 
                 (1 - Y_train) * torch.log(1 - hypothesis)).mean()
        
        cost.backward()
        optimizer.step()
        
        if step % 1000 == 0:
            print(f'Step: {step}, Cost: {cost.item():.4f}')
            
    hypothesis_test = model(X_test)
    predicted = (hypothesis_test > 0.5).float()
    accuracy = (predicted == Y_test).float().mean()

    print(f'\n\n\naccuracy: {accuracy:.4f} ({accuracy*100:.1f}%)')