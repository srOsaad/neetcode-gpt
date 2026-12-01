import numpy as np
from numpy.typing import NDArray


class Solution:
    def ln(self, x):
        return np.log(np.exp(x))

    def binary_cross_entropy(self, y_true: NDArray[np.float64], y_pred: NDArray[np.float64]) -> float:
        # y_true: true labels (0 or 1)
        # y_pred: predicted probabilities
        # Hint: clip y_pred to [1e-7, 1 - 1e-7] to avoid log(0)
        # return round(your_answer, 4)
        y_pred = np.clip(np.array(y_pred, dtype=float), 1e-7, 1 - 1e-7) 
        for i in range(len(y_true)):
            if y_true[i] == 0:
                y_pred[i] = 1 - y_pred[i]
        
        ans = round((-1/len(y_true))*np.sum(np.log(y_pred)),4)

        print(int(ans))
       # ans *= (-1 if int(ans) == 0 else 1)
        return ans

    def categorical_cross_entropy(self, y_true: NDArray[np.float64], y_pred: NDArray[np.float64]) -> float:
        # y_true: one-hot encoded true labels (shape: n_samples x n_classes)
        # y_pred: predicted probabilities (shape: n_samples x n_classes)
        # Hint: clip y_pred to [1e-7, 1 - 1e-7] to avoid log(0)
        # return round(your_answer, 4)
        y_pred = np.clip(np.array(y_pred, dtype=float), 1e-7, 1 - 1e-7) 
        y_true *= np.log(y_pred)
        ans = round((-1/len(y_true))*np.sum(y_true),4)
        #ans *= (-1 if int(ans) == 0 else 1)
        return ans
        pass
