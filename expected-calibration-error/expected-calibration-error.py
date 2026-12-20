import numpy as np
def expected_calibration_error(y_true: list, y_pred: list, n_bins: int) -> float:
    """
    Returns the calibration error as a float.
    """
    # Write code here
    bin_w = 1/n_bins
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    bin_pred = np.array([int(y_pred[i]/(1/n_bins)) for i in range(len(y_pred))])
    print(bin_pred)
    acc = [np.sum(y_true[bin_pred == i])/len(bin_pred == i) for i in range(n_bins)]
    conf = [np.sum(y_pred[bin_pred == i])/len(bin_pred == i) for i in range(n_bins)]
    ECE = np.sum([(len(bin_pred == i)/len(y_pred))*np.abs(acc[i]-conf[i]) for i in range(n_bins)])
    return ECE