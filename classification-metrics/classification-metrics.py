import numpy as np

def classification_metrics(y_true: list[int], y_pred: list[int], average: str = "micro", pos_label: int = 1) -> dict:
    """
    Returns a dictionary containing accuracy, precision, recall, and f1. Rounding to six decimals is optional.
    """
    tpc = {}
    fpc = {}
    fnc = {}
    Pc ={}
    Rc = {}
    Fc = {}
    nc = {}
    # Write code here
    for  y_hat_pos, y_hat in enumerate(y_pred):
        y_star = y_true[y_hat_pos]
        if(y_hat == y_star):
            if(y_hat not in tpc.keys()):
                tpc[y_hat]=0
            tpc[y_hat] += 1
        else:
            if(y_hat not in fpc.keys()):
                fpc[y_hat]=0
            fpc[y_hat] +=1
            
            if(y_star not in fnc.keys()):
                fnc[y_star]=0
            fnc[y_star] +=1
    classes = np.unique(np.concatenate([y_pred, y_true]))
    K = len(classes)
    tpc_val = np.array([tpc.get(c, 0) for c in classes])
    fpc_val = np.array([fpc.get(c, 0) for c in classes])
    fnc_val = np.array([fnc.get(c, 0) for c in classes])
    nc_val = np.array([tpc.get(c, 0)+fnc.get(c,0) for c in classes])

    N = np.sum(nc_val)
    accuracy = np.sum(tpc_val)/N
    precision = 0 
    recall = 0 
    f1 = 0
    match average:
        case "micro":
            precision = np.sum(tpc_val)/np.sum(np.concatenate([tpc_val,fpc_val]))
            recall = np.sum(tpc_val)/np.sum(np.concatenate([tpc_val, fnc_val]))
            f1 = 2*np.sum(tpc_val)/np.sum(np.concatenate([2*tpc_val, fnc_val,fpc_val]))
        case "macro":
            precision =(np.sum(tpc_val/(tpc_val+fpc_val)))/K
            recall = (np.sum(tpc_val/(tpc_val+fnc_val)))/K
            f1 = (np.sum(2*tpc_val/(2*tpc_val+fpc_val+fnc_val)))/K
        case "weighted":
            precision =(np.sum(tpc_val*nc_val/(tpc_val+fpc_val)))/N
            recall = (np.sum(tpc_val*nc_val/(tpc_val+fnc_val)))/N
            f1 = (np.sum(2*tpc_val*nc_val/(2*tpc_val+fpc_val+fnc_val)))/N
        case "binary":
            precision = tpc.get(pos_label, 0)/(tpc.get(pos_label, 0)+fpc.get(pos_label, 0))
            recall = tpc.get(pos_label, 0) / (tpc.get(pos_label, 0)+fnc.get(pos_label, 0))
            f1 = 2*tpc.get(pos_label, 0) / (2*tpc.get(pos_label, 0)+fnc.get(pos_label, 0)+ fpc.get(pos_label, 0))
    return {"accuracy": accuracy, "precision": precision, "recall": recall, "f1": f1}