import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

TOY_CUP_SIZES_ML = np.array(
    [180, 220, 250, 300, 330, 350, 400, 450, 500],
    dtype=float,
)
TOY_PRICES_PEN = np.array(
    [8.50, 10.30, 11.00, 12.40, 13.60, 13.80, 15.00, 16.90, 18.10],
    dtype=float,
)


def generate_synthetic_menu_data(
    repeats_per_size: int = 8,
    random_seed: int = 21,
) -> tuple[np.ndarray, np.ndarray]:
    """Create a larger, balanced and reproducible coffee-price dataset.

    The nine cup sizes from episode 01 are repeated across synthetic menu
    observations. Random noise represents differences in recipe, location and
    service that cup size alone cannot explain.
    """
    if repeats_per_size < 2:
        raise ValueError("repeats_per_size must be at least 2.")

    cup_sizes, _ = TOY_CUP_SIZES_ML.copy(), TOY_PRICES_PEN.copy()
    rng = np.random.default_rng(random_seed)
    x = np.repeat(cup_sizes, repeats_per_size)

    underlying_price = 3.65 + 0.0292 * x
    unexplained_variation = rng.normal(loc=0.0, scale=0.72, size=x.size)
    y = underlying_price + unexplained_variation

    order = rng.permutation(x.size)
    return x[order], y[order]
x, y = generate_synthetic_menu_data()

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2, random_state=42)

modelo = LinearRegression()
modelo.fit(x_train.reshape(-1, 1), y_train)

preds = modelo.predict(x_test.reshape(-1, 1))

print("MAE:", np.mean(np.abs(preds - y_test)))
print("MAE (sklearn):", mean_absolute_error(y_test, preds))
print("MSE:", np.mean((preds - y_test) ** 2))
print("MSE (sklearn):", mean_squared_error(y_test, preds))
print("RMSE:", np.sqrt(np.mean((preds - y_test) ** 2)))
print("RMSE (sklearn):", root_mean_squared_error(y_test, preds))



plt.scatter(x_test, y_test, color='blue', label='Actual Prices')
plt.scatter(x_train, y_train, color='green', label='Training Data')
plt.plot(x_test, preds, color='red', label='Predicted Prices')
plt.title('Actual vs Predicted Coffee Prices')
plt.xlabel('Cup Size (ml)')
plt.ylabel('Price (PEN)')
plt.legend()
plt.show()