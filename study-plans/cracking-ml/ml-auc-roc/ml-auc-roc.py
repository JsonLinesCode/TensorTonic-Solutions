import numpy as np

def auc_roc(y_true: list, y_scores: list) -> tuple:
    """
    Returns false-positive rates, true-positive rates, and AUC.
    """
    auc = 0
    y_scores = np.array(y_scores)
    sorted_y_scores_indices = np.argsort(-y_scores, kind="stable")
    tpr = [0]
    fpr = [0]
    tp = 0
    fp = 0
    P = np.sum(y_true[:len(y_scores)])
    F = len(y_true[:len(y_scores)]) - P
    C=0
    for i in range(len(sorted_y_scores_indices)):
        cur_index = sorted_y_scores_indices[i]
    
            
        if(y_true[cur_index]):
            tp += 1/P
        else:
            fp += 1/F
        
        if(i+1==len(sorted_y_scores_indices)  or y_scores[cur_index] != y_scores[sorted_y_scores_indices[i+1]]):
            auc+=(fp-fpr[-1])*(tp+tpr[-1])/2
            tpr.append(tp)
            fpr.append(fp)
        
    return  [fpr, tpr, auc]

