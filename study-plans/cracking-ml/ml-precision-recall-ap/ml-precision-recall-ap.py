import numpy as np

def precision_recall_ap(y_true: list, y_scores: list) -> tuple:
    """
    Returns precision values, recall values, and average precision.
    """
    y_true = np.asarray(y_true, dtype=np.uint8)
    y_scores = np.asarray(y_scores, dtype=np.float32)
    order = np.argsort(-y_scores, kind="stable")
    P= np.sum(y_true)
    true_positive =  np.cumsum(y_true[order]==1)
    false_positive =  np.cumsum(y_true[order]==0)
    end_groups = np.append(np.flatnonzero(np.diff(y_scores[order]) != 0), len(y_true)-1)
    precision = np.concatenate(([1], (true_positive[end_groups])/(true_positive[end_groups]+false_positive[end_groups])))
    recall = np.concatenate(([0], true_positive[end_groups]/P))
    ap = np.sum((recall[1:]- recall[:-1])*precision[1:])
    return (precision, recall, ap)