"""Numerical checks for the Coffee and Data gradient descent example."""

from __future__ import annotations

import unittest

import numpy as np

from src.coffee_linear_regression import (
    compare_with_sklearn,
    fit_with_gradient_descent,
    load_toy_coffee_data,
    mean_squared_error,
    standardize,
)


class CoffeeLinearRegressionTests(unittest.TestCase):
    def test_toy_dataset_is_explicit_and_returns_safe_copies(self) -> None:
        x_first, y_first = load_toy_coffee_data()
        x_second, y_second = load_toy_coffee_data()

        self.assertEqual(x_first.tolist(), [180, 220, 250, 300, 330, 350, 400, 450, 500])
        self.assertEqual(
            y_first.tolist(),
            [8.5, 10.3, 11.0, 12.4, 13.6, 13.8, 15.0, 16.9, 18.1],
        )
        self.assertIsNot(x_first, x_second)
        self.assertIsNot(y_first, y_second)

    def test_analytical_gradients_match_finite_differences(self) -> None:
        x, y = load_toy_coffee_data()
        x_scaled, _, _ = standardize(x)
        slope = 1.7
        intercept = 9.2
        error = slope * x_scaled + intercept - y
        grad_slope = 2 * float(np.mean(error * x_scaled))
        grad_intercept = 2 * float(np.mean(error))
        epsilon = 1e-6

        def cost(candidate_slope: float, candidate_intercept: float) -> float:
            prediction = candidate_slope * x_scaled + candidate_intercept
            return mean_squared_error(y, prediction)

        numerical_slope = (
            cost(slope + epsilon, intercept) - cost(slope - epsilon, intercept)
        ) / (2 * epsilon)
        numerical_intercept = (
            cost(slope, intercept + epsilon) - cost(slope, intercept - epsilon)
        ) / (2 * epsilon)

        self.assertAlmostEqual(grad_slope, numerical_slope, places=7)
        self.assertAlmostEqual(grad_intercept, numerical_intercept, places=7)

    def test_gradient_descent_learns_both_parameters_and_reduces_cost(self) -> None:
        x, y = load_toy_coffee_data()
        model, losses = fit_with_gradient_descent(
            x=x,
            y=y,
            learning_rate=0.05,
            epochs=200,
        )

        self.assertNotEqual(model.slope_scaled, 0.0)
        self.assertNotEqual(model.intercept_scaled, 0.0)
        self.assertEqual(len(losses), 201)
        self.assertTrue(np.all(np.diff(losses) <= 1e-12))
        self.assertLess(losses[-1], losses[0])

    def test_gradient_descent_and_sklearn_reach_the_same_line(self) -> None:
        x, y = load_toy_coffee_data()
        model, _ = fit_with_gradient_descent(
            x=x,
            y=y,
            learning_rate=0.05,
            epochs=200,
        )
        sklearn_result = compare_with_sklearn(x, y)

        if sklearn_result is None:
            self.skipTest("scikit-learn is not installed")

        sklearn_slope, sklearn_intercept = sklearn_result
        self.assertAlmostEqual(model.slope_original, sklearn_slope, places=8)
        self.assertAlmostEqual(model.intercept_original, sklearn_intercept, places=8)


if __name__ == "__main__":
    unittest.main()
