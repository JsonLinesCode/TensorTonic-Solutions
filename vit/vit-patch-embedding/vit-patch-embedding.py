import torch

def patch_embed(image: torch.Tensor, patch_size: int,
                W_proj: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
    """
    Returns patch embeddings with shape (B, N, D) and the dtype of image.
    """
    B, H, W, C = image.shape
    P = patch_size
    N = int(H/P) * int(W/P)
    g_h = int(H/P)
    g_w = int(W/P)
    image = image[:, :g_h*P, :g_w*P, :]
    reshaped1 = image.reshape(B, g_h, P, g_w, P, C)
    permuted = reshaped1.permute(0,1,3,2,4,5)
    reshaped2 = permuted.reshape(B, N, P*P*C)
   
    final_tensor = reshaped2.clone() @ W_proj +bias
    return final_tensor
            
            
    