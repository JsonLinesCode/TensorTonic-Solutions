import numpy as np

def auc_roc_trapezoidal(y_true: list, y_scores: list) -> dict:
    """
    Returns ROC coordinates and trapezoidal area.
    """
    y_scores = np.array(y_scores)
    sorted_scores_indices = np.argsort(-y_scores, kind='stable')
    fpr=[0] 
    tpr=[0]
    AUC=0
    P = np.sum(y_true)
    F = len(y_true) - P
    for i in range(len(y_scores)):
        mapped_index = sorted_scores_indices[i]
        mapped_val = y_true[mapped_index]
        new_fpr = fpr[i]+(1-mapped_val)/F
        new_tpr = tpr[i]+mapped_val/P
       
        AUC+=(new_fpr-fpr[i])*(new_tpr+tpr[i])/2
        fpr.append(new_fpr)
        tpr.append(new_tpr)
    return {"tpr":tpr,"fpr": fpr,"auc":AUC}