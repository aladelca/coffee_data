# Coffee and Data

Material inicial para un canal de YouTube sobre análisis de datos explicado desde cero, usando café como hilo narrativo.

La sesión 01 usa una regresión lineal para explicar optimización y gradient descent. Primero se entiende el concepto en pizarra, luego se construye en código y recién después se compara con scikit-learn.

La sesión 02 reutiliza esa recta para explicar residuales, MAE, MSE, RMSE, un baseline de la media y la diferencia entre medir sobre train y evaluar sobre test.

## Estructura

- `docs/coffee-and-data-plan.md`: plan completo del canal, formato, primera temporada y guion base.
- `docs/coffee-and-data-temporadas.md`: mapa de temporadas a largo plazo (T1–T52), análisis crítico del catálogo y ruta recomendada para las próximas 8 temporadas.
- `docs/coffee-and-data-episodio-02.md`: guion de producción, tiempos, resultados y advertencias conceptuales del episodio 02.
- `slides/coffee-and-data-regresion-lineal.md`: presentación de la sesión 01 en formato Marp.
- `slides/coffee-and-data-metricas-error.md`: presentación de la sesión 02 en formato Marp.
- `src/coffee_linear_regression.py`: gradient descent from scratch con nueve datos de juguete explícitos.
- `src/coffee_regression_metrics.py`: métricas from scratch, baseline e introducción reproducible a train/test.
- `tests/test_coffee_linear_regression.py`: validación de las fórmulas y comparación numérica.
- `tests/test_coffee_regression_metrics.py`: validación de métricas, split, baseline y comparación con scikit-learn.
- `outputs/`: carpeta para gráficos y CSV generados por el script.

Los datos de la sesión son sintéticos y se usan únicamente con fines didácticos. No representan precios recolectados de cafeterías reales.

## Ejecutar el código

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/coffee_linear_regression.py
python src/coffee_regression_metrics.py
```

Los scripts generan:

- `outputs/coffee_dataset.csv`
- `outputs/coffee_toy_data.png`
- `outputs/coffee_regression_fit.png`
- `outputs/coffee_training_loss.png`
- `outputs/episode_02_toy_predictions.csv`
- `outputs/episode_02_train_test_predictions.csv`
- `outputs/episode_02_residuals.png`
- `outputs/episode_02_error_penalties.png`
- `outputs/episode_02_train_test.png`
- `outputs/episode_02_model_vs_baseline.png`

La implementación manual usa gradient descent. `sklearn.linear_model.LinearRegression` puede usar un algoritmo de optimización diferente para resolver mínimos cuadrados; en este dataset ambos métodos producen la misma pendiente y el mismo intercepto a cuatro decimales.

## Ejecutar las pruebas

```bash
python3 -m unittest discover -s tests -v
```

## Ver la presentación

La fuente de la presentación es siempre el archivo Marp:

```bash
slides/coffee-and-data-regresion-lineal.md
slides/coffee-and-data-metricas-error.md
```

Para exportarla a HTML con Marp:

```bash
npx @marp-team/marp-cli slides/coffee-and-data-regresion-lineal.md --html --allow-local-files -o slides/coffee-and-data-regresion-lineal.html
```

Para exportarla a PDF:

```bash
npx @marp-team/marp-cli slides/coffee-and-data-regresion-lineal.md --pdf --allow-local-files -o slides/coffee-and-data-regresion-lineal.pdf
```

Para exportar el episodio 02 a PowerPoint:

```bash
npx @marp-team/marp-cli@latest slides/coffee-and-data-metricas-error.md --allow-local-files -o slides/coffee-and-data-metricas-error.pptx
```
