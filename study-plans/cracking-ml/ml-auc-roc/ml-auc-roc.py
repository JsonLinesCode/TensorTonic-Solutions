import numpy as np

def auc_roc(y_true: list, y_scores: list) -> tuple:
    """
    Returns false-positive rates, true-positive rates, and AUC.
    """
    y_true = np.array(y_true)
    y_scores = np.array(y_scores)
    order  = np.argsort(-y_scores, kind="stable" )
    group_stops = np.append(np.flatnonzero(np.diff(y_scores[order]) != 0 ), len(y_scores)-1)
    true_positives = np.cumsum(y_true[order] == 1)
    false_positives = np.cumsum(y_true[order] == 0)
    tpr = np.concatenate(([0], true_positives[group_stops] / true_positives[-1]))
    fpr = np.concatenate(([0],  false_positives[group_stops] / false_positives[-1]))
    auc = np.sum(np.diff(fpr)* (tpr[1:]+tpr[:-1])/2)
    return [fpr, tpr, auc]
    
    
    