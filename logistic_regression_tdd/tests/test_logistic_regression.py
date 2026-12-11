
import numpy as np

from logistic_regression import MyOwnLogisticRegression


def test_logistic_regression_on_synthetic_data():
    # Generate synthetic binary data
    np.random.seed(42)
    n_samples = 200

    X_class0 = np.random.randn(n_samples // 2, 2) + [1, 1]
    X_class1 = np.random.randn(n_samples // 2, 2) + [3, 3]

    X = np.vstack([X_class0, X_class1])
    y = np.array(
        [0] * (n_samples // 2) + [1] * (n_samples // 2)
    )

    model = MyOwnLogisticRegression(
        learning_rate=0.1,
        n_iters=2000
    )
    model.fit(X, y)

    predictions = model.predict(X)
    accuracy = np.mean(predictions == y)

    assert accuracy > 0.95


def test_predict_returns_correct_shape():
    model = MyOwnLogisticRegression()

    X = np.array([[1, 2], [2, 3], [3, 4]])
    y = np.array([0, 1, 0])

    model.fit(X, y)
    preds = model.predict(X)

    assert preds.shape == y.shape
