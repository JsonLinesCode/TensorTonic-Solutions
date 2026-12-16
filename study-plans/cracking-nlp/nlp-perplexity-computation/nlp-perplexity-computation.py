import numpy as np

def compute_perplexity(token_ids: list, logits: list) -> dict:
    """
    Returns a dictionary with token_probabilities, token_nlls, avg_nll, perplexity, and sequence_log_prob.
    """
    eps = 1e-12
    token_ids = np.array(token_ids)
    logits = np.array(logits)
    V=np.shape(logits)[1]
    N=np.size(token_ids)
    token_probabilities = []
    token_nlls = []
    for i in range(N-1):
        pi = np.exp(logits[i][token_ids[i+1]]-np.max(logits[i]))/np.sum(np.exp(logits[i]-np.max(logits[i])))
        token_probabilities.append(pi)
        token_nlls.append(-np.log(pi + eps))
    avg_nll = np.sum(token_nlls)/(N-1)
    perplexity = np.exp(avg_nll)
    sequence_log_prob = -np.sum(token_nlls)
    
    
    return {"token_probabilities":token_probabilities, "token_nlls": token_nlls, "avg_nll": avg_nll, "perplexity": perplexity, "sequence_log_prob":sequence_log_prob }