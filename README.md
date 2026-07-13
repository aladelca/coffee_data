# Coffee and Data

Material inicial para un canal de YouTube sobre análisis de datos explicado desde cero, usando café como hilo narrativo.

La sesión 01 usa una regresión lineal para explicar optimización y gradient descent. Primero se entiende el concepto en pizarra, luego se construye en código y recién después se compara con scikit-learn.

## Estructura

- `docs/coffee-and-data-plan.md`: plan completo del canal, formato, primera temporada y guion base.
- `slides/coffee-and-data-regresion-lineal.md`: presentación de la sesión 01 en formato Marp.
- `src/coffee_linear_regression.py`: gradient descent from scratch con nueve datos de juguete explícitos.
- `tests/test_coffee_linear_regression.py`: validación de las fórmulas y comparación numérica.
- `outputs/`: carpeta para gráficos y CSV generados por el script.

Los datos de la sesión son sintéticos y se usan únicamente con fines didácticos. No representan precios recolectados de cafeterías reales.

## Ejecutar el código

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/coffee_linear_regression.py
```

El script genera:

- `outputs/coffee_dataset.csv`
- `outputs/coffee_toy_data.png`
- `outputs/coffee_regression_fit.png`
- `outputs/coffee_training_loss.png`

La implementación manual usa gradient descent. `sklearn.linear_model.LinearRegression` puede usar un algoritmo de optimización diferente para resolver mínimos cuadrados; en este dataset ambos métodos producen la misma pendiente y el mismo intercepto a cuatro decimales.

## Ejecutar las pruebas

```bash
python3 -m unittest discover -s tests -v
```

## Ver la presentación

La fuente de la presentación es siempre el archivo Marp:

```bash
slides/coffee-and-data-regresion-lineal.md
```

Para exportarla a HTML con Marp:

```bash
npx @marp-team/marp-cli slides/coffee-and-data-regresion-lineal.md --html --allow-local-files -o slides/coffee-and-data-regresion-lineal.html
```

Para exportarla a PDF:

```bash
npx @marp-team/marp-cli slides/coffee-and-data-regresion-lineal.md --pdf --allow-local-files -o slides/coffee-and-data-regresion-lineal.pdf
```
