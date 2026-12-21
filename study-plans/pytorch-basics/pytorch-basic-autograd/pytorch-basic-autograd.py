import torch

def compute_gradient(values: torch.Tensor) -> torch.Tensor:
    """
    Returns a float32 gradient tensor with the same shape as values.
    """
   
    values.requires_grad_()
    out = (values.pow(3)+2*values).sum()
    out.backward()
    return values.grad

    
