import torch

def classification_head(encoder_output: torch.Tensor,
                        W_head: torch.Tensor) -> torch.Tensor:
    """
    Returns class logits with shape (B, C) and the dtype of encoder_output.
    """
    B, N, D = encoder_output.shape
    C = W_head.shape[1]
    h = encoder_output[:,0,:]
    mu_b = torch.mean(h, dim=-1, keepdim=True)
    sigma = torch.var(h, dim=-1, keepdim=True, correction=0)
    #print(mu_b.shape, sigma.shape)
    eps = 1e-6
    h_hat = (h-mu_b)/torch.sqrt(sigma+eps)
    #print(f"B: {B}, C: {C}")
    #print(h_hat.shape, W_head.shape)
    logits = h_hat @ W_head
    #print(logits.shape)
    return logits
    