import torch

def tensor_op(x: torch.Tensor, y: torch.Tensor, op: str) -> torch.Tensor:
    """
    Returns the operation result as a float32 tensor.
    """
    ft=None
    match op:
        case "add":
            ft= x+y
        case "matmul":
            ft = x@y
        case "power":
            ft=x.pow(y)
        case "multiply":
            ft=x*y
        case "max":
            ft=torch.max(x,y)
    return ft
