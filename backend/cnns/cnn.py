import torch
import torch.nn as nn
import torch.nn.functional as F
import torchaudio.transforms as T

# AI Generated using Torch

class DementiaCNN(nn.Module):
    def __init__(self):
        super(DementiaCNN, self).__init__()
        self.conv1 = nn.Conv2d(1, 16, kernel_size=3, stride=1, padding=1)
        self.pool = nn.MaxPool2d(2, 2)
        self.conv2 = nn.Conv2d(16, 32, kernel_size=3, stride=1, padding=1)
        self.fc1 = nn.Linear(32 * 32 * 32, 64)  # adjust dimensions based on input size
        self.fc2 = nn.Linear(64, 1)  # binary classification (dementia vs healthy)
    
    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = x.view(-1, 32 * 32 * 32)  # flatten
        x = F.relu(self.fc1(x))
        x = torch.sigmoid(self.fc2(x))
        return x