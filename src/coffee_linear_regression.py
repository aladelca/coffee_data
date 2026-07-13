"""Coffee and Data: optimization and gradient descent from scratch.

This script uses a small, deterministic toy dataset to show how gradient
descent minimizes mean squared error for a straight line. It then compares the
result with scikit-learn's ``LinearRegression``. Both approaches minimize the
same least-squares objective, although their optimization algorithms differ.

Run:
    python src/coffee_linear_regression.py
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

try:
    from sklearn.linear_model import LinearRegression
except ImportError:  # pragma: no cover - optional comparison
    LinearRegression = None


@dataclass(frozen=True)
class TrainedLine:
    """Line learned on standardized x values, exposed on the original ml scale.

    During training we use x_scaled = (x - x_mean) / x_std because gradient
    descent is easier to control when the input is centered and has a stable
    scale. For interpretation, we convert the learned line back to:

        price = slope_original * size_ml + intercept_original
    """

    slope_scaled: float
    intercept_scaled: float
    x_mean: float
    x_std: float

    @property
    def slope_original(self) -> float:
        """Convert the learned slope from standardized ml back to raw ml."""
        return self.slope_scaled / self.x_std

    @property
    def intercept_original(self) -> float:
        """Adjust the intercept so predictions work with raw cup sizes."""
        return self.intercept_scaled - (self.slope_scaled * self.x_mean / self.x_std)

    def predict(self, x: np.ndarray) -> np.ndarray:
        return self.slope_original * x + self.intercept_original


TOY_CUP_SIZES_ML = np.array(
    [180, 220, 250, 300, 330, 350, 400, 450, 500],
    dtype=float,
)
TOY_PRICES_PEN = np.array(
    [8.50, 10.30, 11.00, 12.40, 13.60, 13.80, 15.00, 16.90, 18.10],
    dtype=float,
)


def load_toy_coffee_data() -> tuple[np.ndarray, np.ndarray]:
    """Return the explicit toy data used in the slides and generated CSV.

    These values are illustrative, not observations collected from real
    coffee shops. Copies are returned so callers cannot mutate the constants.
    """
    return TOY_CUP_SIZES_ML.copy(), TOY_PRICES_PEN.copy()


def standardize(x: np.ndarray) -> tuple[np.ndarray, float, float]:
    x_mean = float(np.mean(x))
    x_std = float(np.std(x))
    if not np.isfinite(x_std) or x_std == 0:
        raise ValueError("x has zero variance; linear regression needs variation.")
    return (x - x_mean) / x_std, x_mean, x_std


def mean_squared_error(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.mean((y_pred - y_true) ** 2))


def fit_with_gradient_descent(
    x: np.ndarray,
    y: np.ndarray,
    learning_rate: float,
    epochs: int,
) -> tuple[TrainedLine, list[float]]:
    """Fit y = slope * x + intercept by manually minimizing MSE.

    The MSE is:

        mean((prediction - real_price) ** 2)

    For a line prediction = slope * x_scaled + intercept, the derivatives are:

        dMSE/dslope = 2 * mean(error * x_scaled)
        dMSE/dintercept = 2 * mean(error)

    Gradient descent moves each parameter in the opposite direction of those
    derivatives. That is why the update uses `-=` instead of `+=`.
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.ndim != 1 or y.ndim != 1 or x.shape != y.shape or x.size < 2:
        raise ValueError("x and y must be one-dimensional arrays of equal length >= 2.")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        raise ValueError("x and y must contain only finite values.")
    if learning_rate <= 0:
        raise ValueError("learning_rate must be greater than zero.")
    if epochs <= 0:
        raise ValueError("epochs must be greater than zero.")

    x_scaled, x_mean, x_std = standardize(x)

    # Both parameters start at zero so the episode visibly demonstrates how
    # gradient descent learns both the slope and the intercept.
    slope = 0.0
    intercept = 0.0
    losses = [mean_squared_error(y, slope * x_scaled + intercept)]

    for _ in range(epochs):
        # 1. Use the current line to predict each coffee price.
        # At the beginning this line is rough; after many updates it improves.
        y_pred = slope * x_scaled + intercept

        # 2. Compare prediction against reality.
        # Positive error means the model predicted too high.
        # Negative error means the model predicted too low.
        error = y_pred - y

        # 3. Compute the slope and intercept gradients.
        # These are the derivatives of MSE with respect to each parameter.
        # They answer: "if I move this parameter, does the error go up or down?"
        grad_slope = 2 * float(np.mean(error * x_scaled))
        grad_intercept = 2 * float(np.mean(error))

        # 4. Move against the gradient because we want lower MSE.
        # learning_rate controls how large each step is.
        slope -= learning_rate * grad_slope
        intercept -= learning_rate * grad_intercept

        # 5. Store the new MSE so we can plot whether optimization is improving.
        losses.append(mean_squared_error(y, slope * x_scaled + intercept))

    # Store both the learned scaled parameters and the scaling values.
    # That lets TrainedLine.predict accept cup sizes in normal ml units.
    model = TrainedLine(
        slope_scaled=slope,
        intercept_scaled=intercept,
        x_mean=x_mean,
        x_std=x_std,
    )
    return model, losses


def save_dataset(output_dir: Path, x: np.ndarray, y: np.ndarray) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    dataset_path = output_dir / "coffee_dataset.csv"
    data = np.column_stack([x, y])
    np.savetxt(
        dataset_path,
        data,
        delimiter=",",
        header="size_ml,price_pen",
        comments="",
        fmt=["%.0f", "%.2f"],
    )
    return dataset_path


def plot_toy_data(output_dir: Path, x: np.ndarray, y: np.ndarray) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    plot_path = output_dir / "coffee_toy_data.png"

    plt.figure(figsize=(9, 5))
    plt.scatter(x, y, color="#6f4e37", s=70)
    plt.title("Datos de juguete: tamaño del vaso y precio")
    plt.xlabel("Tamaño del vaso (ml)")
    plt.ylabel("Precio (S/)")
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(plot_path, dpi=180)
    plt.close()
    return plot_path


def plot_regression(output_dir: Path, x: np.ndarray, y: np.ndarray, model: TrainedLine) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    plot_path = output_dir / "coffee_regression_fit.png"

    x_line = np.linspace(float(np.min(x)) - 20, float(np.max(x)) + 20, 200)
    y_line = model.predict(x_line)

    plt.figure(figsize=(9, 5))
    plt.scatter(x, y, color="#6f4e37", s=70, label="Datos de juguete")
    plt.plot(x_line, y_line, color="#1f77b4", linewidth=2.5, label="Recta aprendida")
    plt.title("Resultado de la optimización")
    plt.xlabel("Tamaño del vaso (ml)")
    plt.ylabel("Precio (S/)")
    plt.grid(alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(plot_path, dpi=180)
    plt.close()
    return plot_path


def plot_training_loss(output_dir: Path, losses: list[float]) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    plot_path = output_dir / "coffee_training_loss.png"

    plt.figure(figsize=(9, 5))
    plt.plot(np.arange(len(losses)), losses, color="#2ca02c", linewidth=2.5)
    plt.title("Gradient descent minimiza la función de costo")
    plt.xlabel("Época")
    plt.ylabel("MSE (escala logarítmica)")
    plt.yscale("log")
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(plot_path, dpi=180)
    plt.close()
    return plot_path


def compare_with_sklearn(x: np.ndarray, y: np.ndarray) -> tuple[float, float] | None:
    if LinearRegression is None:
        return None

    sklearn_model = LinearRegression()
    sklearn_model.fit(x.reshape(-1, 1), y)
    slope = float(sklearn_model.coef_[0])
    intercept = float(sklearn_model.intercept_)
    return slope, intercept


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gradient descent from scratch with toy coffee data."
    )
    parser.add_argument("--epochs", type=int, default=200)
    parser.add_argument("--learning-rate", type=float, default=0.05)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    x, y = load_toy_coffee_data()

    model, losses = fit_with_gradient_descent(
        x=x,
        y=y,
        learning_rate=args.learning_rate,
        epochs=args.epochs,
    )

    dataset_path = save_dataset(args.output_dir, x, y)
    toy_data_plot_path = plot_toy_data(args.output_dir, x, y)
    regression_plot_path = plot_regression(args.output_dir, x, y, model)
    loss_plot_path = plot_training_loss(args.output_dir, losses)

    final_mse = mean_squared_error(y, model.predict(x))
    example_size = np.array([350.0])
    example_prediction = float(model.predict(example_size)[0])

    print("Coffee and Data - optimización con gradient descent")
    print("=" * 54)
    print("Dataset: 9 datos de juguete explícitos (no son observaciones reales)")
    print(f"Datos guardados en: {dataset_path}")
    print(f"Gráfico de los datos: {toy_data_plot_path}")
    print(f"Gráfico de regresión: {regression_plot_path}")
    print(f"Gráfico de optimización: {loss_plot_path}")
    print()
    print("Modelo aprendido con gradient descent:")
    print(f"precio = {model.slope_original:.4f} * tamaño_ml + {model.intercept_original:.4f}")
    print(f"MSE inicial: {losses[0]:.4f}")
    print(f"MSE final: {final_mse:.4f}")
    print(f"Predicción para un café de 350 ml: S/ {example_prediction:.2f}")

    sklearn_result = compare_with_sklearn(x, y)
    if sklearn_result is None:
        print()
        print("Comparación con scikit-learn omitida: instala scikit-learn para verla.")
        return

    sklearn_slope, sklearn_intercept = sklearn_result
    print()
    print("Comparación con scikit-learn:")
    print(f"precio = {sklearn_slope:.4f} * tamaño_ml + {sklearn_intercept:.4f}")
    print()
    print("Mismo objetivo, posible algoritmo de optimización diferente:")
    print("- Este script minimiza el MSE mediante gradient descent iterativo.")
    print("- LinearRegression resuelve mínimos cuadrados con álgebra lineal.")
    print("- En estos datos, ambos llegan al mismo resultado (a 4 decimales).")


if __name__ == "__main__":
    main()
