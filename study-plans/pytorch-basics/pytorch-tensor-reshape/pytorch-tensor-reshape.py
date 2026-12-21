import torch

def reshape_tensor(x: torch.Tensor, op: str) -> torch.Tensor:
    """
    Returns the reshaped float32 tensor, including a scalar tensor after a complete squeeze.
    """
    ft  = None
    match op:
        case "flatten":
            ft = torch.flatten(x)
        case "squeeze":
            ft= torch.squeeze(x)
        case "transpose":
            ft = x.T
    return ft
