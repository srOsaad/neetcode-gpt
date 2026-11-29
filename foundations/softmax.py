import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        max_z = np.max(z)
        sum_z = 0

        for x in z:
            sum_z += math.e ** (x - max_z)
        
        print(sum_z)
        # z is a 1D NumPy array of logits
        # Hint: subtract max(z) for numerical stability before computing exp
        # return np.round(your_answer, 4)
        return np.array([np.round((math.e ** (x - max_z))/sum_z,4) for x in z])
