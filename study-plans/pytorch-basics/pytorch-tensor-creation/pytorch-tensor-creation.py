import torch

def create_tensor(method: str, shape: list, value: float = 0.0) -> torch.Tensor:
    """
    Returns a float32 tensor with the requested shape.
    """
    tensor = None
    match method:
        case "zeros":
            tensor = torch.zeros(shape)
        case "ones":
            tensor = torch.ones(shape)
        case "full":
            tensor = value * torch.ones(shape)
    return tensor