import torch
import torch.nn as nn

class SimpleNet(nn.Module):
    def __init__(self, in_features: int, hidden_size: int, out_features: int):
        super().__init__()
       
        self.l1 = nn.Linear(in_features,hidden_size)
        self.l2 = nn.Linear(hidden_size, out_features)
        pass

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        Returns a float32 tensor of shape (batch, out_features).
        """
        H=torch.relu(self.l1(x))
        Y = self.l2(H)
        return Y
