class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        x = init
        if learning_rate == 0 or x == 0:
            return round(float(x),5)

        while iterations > 0:
            x = x - learning_rate * 2 * x
            iterations -= 1
        
        return round(x,5)
