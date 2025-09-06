import numpy as np
def fit_linear(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    Xb = np.c_[np.ones(len(X)), X]
    return np.linalg.pinv(Xb.T @ Xb) @ Xb.T @ y
def predict(w, X):
    X = np.asarray(X, float); Xb = np.c_[np.ones(len(X)), X]; return Xb @ w
if __name__ == "__main__":
    X = [[-80,10,5],[-90,6,20],[-70,14,2]]; y=[10,14,6]
    w = fit_linear(X,y); print("weights:", w); print("pred:", predict(w,[[-85,9,10]]))
