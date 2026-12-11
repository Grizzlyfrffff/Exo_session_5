
import numpy as np


class MyOwnLogisticRegression:
    def __init__(self, learning_rate=0.001, n_iters=10000):
        self.lr = learning_rate
        self.n_iters = n_iters
        self.weights = None
        self.bias = None

    def fit(self, X, y):
        n_samples, n_features = X.shape

        # Initialize parameters
        self.weights = np.zeros(n_features)
        self.bias = 0.0

        # Gradient descent
        for _ in range(self.n_iters):
            # Linear combination
            linear_model = np.dot(X, self.weights) + self.bias

            # Apply sigmoid
            y_predicted = self._sigmoid(linear_model)

            # Compute gradients
            dw = (1 / n_samples) * np.dot(
                X.T, (y_predicted - y)
            )
            db = (1 / n_samples) * np.sum(
                y_predicted - y
            )

            # Update parameters
            self.weights -= self.lr * dw
            self.bias -= self.lr * db

        return self

    def predict(self, X):
        linear_model = np.dot(X, self.weights) + self.bias
        y_predicted = self._sigmoid(linear_model)

        # Convert probabilities into class labels
        y_predicted_cls = (y_predicted > 0.5).astype(int)

        return y_predicted_cls

    def _sigmoid(self, z):
        # Clip values to avoid numerical overflow
        z = np.clip(z, -500, 500)
        return 1 / (1 + np.exp(-z))
