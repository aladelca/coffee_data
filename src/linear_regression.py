import numpy as np

TOY_CUP_SIZES_ML = np.array(
    [180, 220, 250, 300, 330, 350, 400, 450, 500],
    dtype=float,
)
TOY_PRICES_PEN = np.array(
    [8.50, 10.30, 11.00, 12.40, 13.60, 13.80, 15.00, 16.90, 18.10],
    dtype=float,
)

def standardize(x: np.ndarray) -> tuple[np.ndarray, float, float]:
    x_mean = float(np.mean(x))
    x_std = float(np.std(x))
    if not np.isfinite(x_std) or x_std == 0:
        raise ValueError("x has zero variance; linear regression needs variation.")
    return (x - x_mean) / x_std, x_mean, x_std

def mean_squared_error(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.mean((y_pred - y_true) ** 2))


x = np.asanyarray(TOY_CUP_SIZES_ML, dtype=float)
y = np.asanyarray(TOY_PRICES_PEN, dtype=float)

x_scaled, x_mean, x_std = standardize(x)

slope = 0.0
intercept = 0.0
losses = []
epochs = 1000
for _ in range(epochs):
    y_pred = slope * x_scaled + intercept
    error = y_pred - y
    grad_slope = 2 * float(np.mean(error * x_scaled))
    grad_intercept = 2 * float(np.mean(error))
    learning_rate = 0.01
    slope -= learning_rate * grad_slope
    intercept -= learning_rate * grad_intercept
    # Calculamos el error
    mse = mean_squared_error(y, y_pred)
    losses.append(mse)

print(f"Final slope: {slope:.4f}, intercept: {intercept:.4f}")

# Validación con sklearn

from sklearn.linear_model import LinearRegression

modelo = LinearRegression()
modelo.fit(x_scaled.reshape(-1, 1), y)
print(f"Sklearn slope: {modelo.coef_[0]:.4f}, intercept: {modelo.intercept_:.4f}")
