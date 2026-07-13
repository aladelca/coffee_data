---
marp: true
theme: default
paginate: true
size: 16:9
math: katex
header: 'COFFEE & DATA  ·  Ep. 01'
footer: 'Optimización y gradient descent  ·  coffee-and-data'
style: |
  /* ---------- Paleta (light, derivada de aladelca) ---------- */
  :root {
    --bg:       #ffffff;
    --surface:  #f5f2ed;
    --border:   #e4ddd2;
    --text:     #18120d;
    --text-2:   #2a221c;
    --muted:    #6b6358;
    --accent:   #8b6f4e;
  }

  /* ---------- Base ---------- */
  section {
    background: var(--bg);
    color: var(--text);
    font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif;
    font-size: 30px;
    padding: 60px 70px 70px 70px;
    line-height: 1.5;
  }

  h1, h2, h3 {
    color: var(--text);
    font-weight: 700;
    letter-spacing: -0.015em;
    margin-top: 0;
  }
  h1 { font-size: 1.55em; line-height: 1.1; }
  h2 { font-size: 1.2em;  line-height: 1.15; color: var(--muted); font-weight: 500; }
  h3 { font-size: 1.0em;  color: var(--muted); font-weight: 500; }

  strong { color: var(--accent); font-weight: 600; }
  em     { color: var(--accent); font-style: normal; font-weight: 500; }

  blockquote {
    border-left: 3px solid var(--accent);
    background: transparent;
    padding: 6px 22px;
    margin: 18px 0;
    color: var(--text);
    font-style: normal;
    font-size: 1.0em;
  }

  ul, ol { margin: 0.4em 0; }
  li { margin: 0.25em 0; }
  li::marker { color: var(--accent); }

  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.8em;
  }
  th, td {
    border-bottom: 1px solid var(--border);
    padding: 8px 14px;
    text-align: center;
  }
  th { color: var(--accent); font-weight: 600; }

  hr {
    border: none;
    border-top: 1px solid var(--border);
    margin: 1em 0;
  }

  /* ---------- Código ---------- */
  code {
    font-family: 'JetBrains Mono', 'Fira Code', Menlo, monospace;
    background: var(--surface);
    color: var(--text-2);
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 0.85em;
  }
  pre {
    background: var(--surface);
    color: var(--text);
    border-radius: 8px;
    padding: 22px 26px;
    border: 1px solid var(--border);
    box-shadow: none;
  }
  pre code {
    background: transparent;
    color: var(--text);
    padding: 0;
    font-size: 0.78em;
    line-height: 1.6;
  }

  /* ---------- LaTeX (KaTeX) ---------- */
  .katex { color: var(--text); }
  .katex-display {
    margin: 0.7em 0;
  }

  /* ---------- Marca header/footer ---------- */
  header {
    color: var(--muted);
    font-weight: 500;
    font-size: 0.5em;
    letter-spacing: 0.22em;
    text-transform: uppercase;
  }
  footer {
    color: var(--muted);
    font-size: 0.48em;
    letter-spacing: 0.06em;
    opacity: 0.7;
  }
  section::after {
    color: var(--muted);
    font-weight: 500;
    opacity: 0.6;
  }

  /* ---------- Variantes ---------- */

  /* Portada */
  section.cover {
    padding: 90px;
    justify-content: center;
  }
  section.cover h1 {
    font-size: 2.8em;
    line-height: 1.0;
    margin-bottom: 0.2em;
    letter-spacing: -0.025em;
  }
  section.cover h2 {
    color: var(--accent);
    font-size: 0.85em;
    font-weight: 500;
    margin-bottom: 1.5em;
    text-transform: uppercase;
    letter-spacing: 0.22em;
  }
  section.cover p { font-size: 1.05em; color: var(--muted); }

  /* Divisor de capítulo */
  section.chapter {
    justify-content: center;
    padding: 90px;
  }
  section.chapter .tag {
    color: var(--accent);
    font-size: 0.55em;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    font-weight: 500;
    margin-bottom: 0.8em;
  }
  section.chapter h1 {
    font-size: 2.4em;
    line-height: 1.05;
    letter-spacing: -0.02em;
  }
  section.chapter p {
    color: var(--muted);
    font-size: 0.95em;
    margin-top: 1.2em;
    max-width: 75%;
  }

  /* Fórmula destacada */
  section.formula {
    justify-content: center;
    text-align: center;
  }
  section.formula h2 {
    color: var(--muted);
    font-size: 0.65em;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.22em;
    margin-bottom: 1.2em;
  }
  section.formula .katex-display {
    font-size: 1.6em;
    margin: 0.5em auto;
  }
  section.formula p {
    color: var(--muted);
    font-size: 0.85em;
    margin-top: 1.5em;
  }

  /* Takeaway / cita gorda */
  section.takeaway {
    justify-content: center;
    text-align: center;
    padding: 90px;
  }
  section.takeaway h1 {
    color: var(--text);
    font-size: 2.0em;
    line-height: 1.2;
    letter-spacing: -0.02em;
  }
  section.takeaway h1 em,
  section.takeaway h1 strong {
    color: var(--accent);
    font-weight: 700;
  }
  section.takeaway p { font-size: 1.0em; color: var(--muted); }

  /* Slides con mucho código */
  section.small-code pre code { font-size: 0.68em; }
  section.compact { font-size: 26px; }

  /* Slides con gráficos generados por el script */
  section.chart img {
    display: block;
    max-height: 410px;
    max-width: 92%;
    margin: 8px auto 0;
  }

  /* Dos columnas */
  section.split { display: flex; flex-direction: column; }
  section.split .cols {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 32px;
    margin-top: 0.5em;
  }
---

<!-- _class: cover -->
<!-- _paginate: false -->

## Episodio 01

# Regresión lineal simple.

Cómo una **recta** encuentra sus mejores parámetros.

---

<!-- _class: takeaway -->

# Primero pizarra.
# Luego código.
# Recién después, la **librería**.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 1</p>

# La pregunta de optimización.

<p>Antes de tocar Python, antes de tocar fórmulas: ¿qué queremos responder?</p>

---

# Tenemos datos de café.

- **Tamaño** del vaso, en ml.
- **Precio** en soles.

> ¿Podemos estimar el precio usando *solo* el tamaño?

Usaremos una recta para entender una pregunta más profunda:

> ¿Cómo encuentra un algoritmo los parámetros que reducen el error?

---

<!-- _class: compact -->

# Nuestro dataset de juguete.

| Tamaño (ml) | Precio (S/) | Tamaño (ml) | Precio (S/) | Tamaño (ml) | Precio (S/) |
|---:|---:|---:|---:|---:|---:|
| 180 | 8.50 | 300 | 12.40 | 400 | 15.00 |
| 220 | 10.30 | 330 | 13.60 | 450 | 16.90 |
| 250 | 11.00 | 350 | 13.80 | 500 | 18.10 |

> Son datos **sintéticos y explícitos**, creados únicamente para aprender. No son precios recolectados de cafeterías reales.

---

<!-- _class: chart -->

# Antes del modelo: mirar.

![Nube de puntos del dataset de juguete](../outputs/coffee_toy_data.png)

---

# ¿Qué vemos?

Una **nube de puntos** nos dice si vale la pena intentar una recta.

- $x$ → tamaño del vaso.
- $y$ → precio del café.

Si los puntos suben de izquierda a derecha, hay tendencia.

Si parecen ruido puro, ninguna recta te va a salvar.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 2</p>

# El modelo, en una línea.

<p>Una recta no entiende de café. Solo resume una tendencia.</p>

---

<!-- _class: formula -->

## El modelo

$$\text{precio} = m \cdot \text{tamaño} + b$$

$$y = m \, x + b$$

Dos números ($m$ y $b$) describen toda la recta.

---

# ¿Qué significa cada parte?

- $m$ → cuánto sube el precio cuando aumenta el tamaño.
- $b$ → punto de partida: precio teórico cuando $x = 0$.
- $x$ → tamaño del vaso (lo que sabemos).
- $y$ → precio (lo que queremos predecir).

> El trabajo del algoritmo: encontrar el mejor $m$ y el mejor $b$.

---

<!-- _class: formula -->

## Predecir es aplicar la recta

$$\hat{y}_i = m \, x_i + b$$

$$e_i = \hat{y}_i - y_i$$

Ese error es la materia prima de todo lo que viene.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 3</p>

# ¿Cómo medimos
# que la recta es mala?

<p>Necesitamos un número. Uno solo. Que resuma qué tan lejos está el modelo de la realidad.</p>

---

# El residual.

Diferencia con signo entre **lo que el modelo predijo** y **el valor del dato**.

- Residual chico → la recta acertó cerca.
- Residual grande → la recta falló feo en ese punto.

En este episodio usamos $e_i = \hat{y}_i-y_i$, igual que el código.

---

<!-- _class: formula -->

## Error cuadrático medio

$$\text{MSE} = \frac{1}{n}\sum_{i=1}^{n}\bigl(\hat{y}_i - y_i\bigr)^2$$

¿Por qué al cuadrado?

Para que errores positivos y negativos **no se cancelen**, y para **castigar más** los errores grandes.

---

<!-- _class: takeaway -->

# El MSE es **un solo número**.
# Si baja, el ajuste mejora en los **datos de entrenamiento**.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 4</p>

# ¿Cómo aprende
# una recta?

<p>Spoiler: no es magia. Es optimización. Una idea de cálculo bien aplicada.</p>

---

# La idea, en cuatro pasos.

1. Empezar con una recta cualquiera.
2. Medir el error (MSE).
3. Mover $m$ y $b$ un poquito en la dirección correcta.
4. Repetir hasta que el error deje de bajar.

El "en la dirección correcta" es lo único que falta entender.

---

# Gradient descent.

El **gradiente** responde una pregunta concreta:

> ¿En qué dirección debo mover $m$ y $b$ para que el MSE **baje**?

No es magia. Es derivar la función de costo y dejarse caer cuesta abajo.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 5</p>

# La matemática detrás
# del aprendizaje.

<p>Ahora sí: derivamos. Esta misma lógica de optimización reaparece en muchos modelos, incluidas las redes neuronales.</p>

---

# Notación rápida.

Para cada café $i$:

- $x_i$ → tamaño.
- $y_i$ → precio real.
- $\hat{y}_i$ → precio predicho.

El modelo dice:

$$\hat{y}_i = m \, x_i + b$$

---

<!-- _class: formula -->

## Función de costo

$$J(m, b) = \frac{1}{n}\sum_{i=1}^{n}\bigl(m \, x_i + b - y_i\bigr)^2$$

Esta es la función que vamos a **minimizar**.

Depende de $m$ y $b$. Cambia uno, cambia el error.

---

<!-- _class: compact -->
<!-- _header: "" -->
<!-- _footer: "" -->

# Definimos el error por punto.

$$e_i = m \, x_i + b - y_i$$

Entonces el MSE se lee corto:

$$J(m, b) = \frac{1}{n}\sum_{i=1}^{n} e_i^{\,2}$$

La recta aprende cuando logra **bajar ese promedio**.

---

# Pausa: la regla de la cadena.

Cuando una función está **envuelta** dentro de otra, derivamos en dos pasos:

> Derivada de **afuera** (dejando lo de adentro igual) $\times$ derivada de **adentro**.

Formalmente, si $f$ está envuelta sobre $g(x)$:

$$\frac{d}{dx}\, f\bigl(g(x)\bigr) \;=\; f'\bigl(g(x)\bigr) \cdot g'(x)$$

Suena raro. Con un número se entiende.

---

# Probémosla con $(3x + 2)^{\,2}$.

Hay dos funciones empaquetadas:

- **Adentro:** $\;u = 3x + 2$
- **Afuera:** $\;u^{\,2}$

Derivamos cada una por separado:

- Afuera: $\;\frac{d}{du}\, u^{\,2} = 2u = 2(3x+2)$
- Adentro: $\;\frac{d}{dx}\,(3x+2) = 3$

Multiplicamos las dos:

$$\frac{df}{dx} \;=\; 2(3x+2) \cdot 3 \;=\; 6(3x+2)$$

---

<!-- _class: compact -->

# Aplicamos la regla de la cadena a $e_i^{\,2}$.

Tenemos dos funciones:

- **Función interna:** $e_i(m)=m\,x_i+b-y_i$
- **Función externa:** $g(u)=u^2$

Como $e_i(m)^2=g\bigl(e_i(m)\bigr)$, la regla de la cadena dice:

$$
\frac{\partial e_i^{\,2}}{\partial m}
=
\underbrace{2e_i}_{\text{derivada externa}}
\cdot
\underbrace{\frac{\partial e_i}{\partial m}}_{\text{derivada interna}}
$$

Solo falta calcular $\partial e_i/\partial m$.

---

# Cerramos la derivada en $m$.

El "adentro" es $e_i = m\,x_i + b - y_i$. Derivando respecto a $m$:

$$\frac{\partial e_i}{\partial m} = x_i$$

Sustituyendo en la regla de la cadena:

$$\frac{\partial\, e_i^{\,2}}{\partial m} = 2\, e_i \cdot x_i$$

Promediando sobre todos los cafés, sale el gradiente.

---

<!-- _class: formula -->

## Gradiente de la pendiente

$$\frac{\partial J}{\partial m} = \frac{2}{n}\sum_{i=1}^{n} e_i \, x_i$$

En código:

```python
grad_slope = 2 * np.mean(error * x_scaled)
```

---

# Cerramos la derivada en $b$.

Mismo "adentro": $e_i = m\,x_i + b - y_i$. Derivando respecto a $b$:

$$\frac{\partial e_i}{\partial b} = 1$$

Sustituyendo en la regla de la cadena:

$$\frac{\partial\, e_i^{\,2}}{\partial b} = 2\, e_i$$

Promediando sobre todos los cafés, sale el gradiente.

---

<!-- _class: formula -->

## Gradiente del intercepto

$$\frac{\partial J}{\partial b} = \frac{2}{n}\sum_{i=1}^{n} e_i$$

En código:

```python
grad_intercept = 2 * np.mean(error)
```

---

<!-- _class: formula -->

## Regla de actualización

$$m \;\leftarrow\; m - \alpha \cdot \frac{\partial J}{\partial m}$$

$$b \;\leftarrow\; b - \alpha \cdot \frac{\partial J}{\partial b}$$

$\alpha$ es el **learning rate**: el tamaño del paso.

---

# ¿Por qué *restamos*?

El gradiente apunta hacia **donde el MSE sube**.

Nosotros queremos que el MSE **baje**.

Entonces caminamos en sentido **contrario**.

> Si sumáramos, el modelo aprendería al revés y empeoraría en cada paso.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 6</p>

# De la fórmula al código.

<p>Si la matemática quedó clara, lo que viene es traducción directa.</p>

---

<!-- _class: formula -->

## Resumen

$$\hat{y}_i = m \, x_i + b \qquad e_i = \hat{y}_i - y_i$$

$$\frac{\partial J}{\partial m} = \frac{2}{n}\sum_i e_i \, x_i \qquad \frac{\partial J}{\partial b} = \frac{2}{n}\sum_i e_i$$

$$m \leftarrow m - \alpha \frac{\partial J}{\partial m} \qquad b \leftarrow b - \alpha \frac{\partial J}{\partial b}$$

Eso. *Eso* es entrenar una recta.

---

<!-- _class: formula -->

## La misma derivada, con datos escalados

$$z_i = \frac{x_i-\mu_x}{\sigma_x} \qquad \hat{y}_i = m_z z_i+b_z$$

$$\frac{\partial J}{\partial m_z}=\frac{2}{n}\sum_i e_i z_i
\qquad
\frac{\partial J}{\partial b_z}=\frac{2}{n}\sum_i e_i$$

En el código, `x_scaled` es $z$; por eso el gradiente multiplica `error * x_scaled`.

---

<!-- _class: compact -->

# Un punto de partida visible.

```python
slope = 0.0
intercept = 0.0
```

La primera recta predice **cero** para todos los tamaños.

Ambos parámetros tendrán que moverse. Así podemos observar que gradient descent aprende tanto la pendiente como el intercepto.

---

<!-- _class: small-code -->

# El bucle completo.

```python
for _ in range(epochs):
    y_pred = slope * x_scaled + intercept
    error = y_pred - y

    grad_slope = 2 * float(np.mean(error * x_scaled))
    grad_intercept = 2 * float(np.mean(error))

    slope -= learning_rate * grad_slope
    intercept -= learning_rate * grad_intercept

    losses.append(mean_squared_error(y, slope * x_scaled + intercept))
```

Gradient descent aplicado a una recta. Punto.

---

# Paso 1 — predecir.

```python
y_pred = slope * x_scaled + intercept
```

La recta actual toma cada tamaño y devuelve un precio estimado.

`slope` e `intercept` son los parámetros que el modelo está **aprendiendo**.

---

# ¿Por qué `x_scaled`?

Los tamaños están en ml: 180, 250, 350, 500.

Números grandes hacen los pasos del gradiente inestables.

Por eso **estandarizamos**:

$$z = x_{\text{scaled}} = \frac{x - \mu_x}{\sigma_x}$$

Los parámetros entrenados describen $\hat y=m_z z+b_z$. Para volver a mililitros:

$$m=\frac{m_z}{\sigma_x}
\qquad
b=b_z-\frac{m_z\mu_x}{\sigma_x}$$

---

# Paso 2 — calcular el error.

```python
error = y_pred - y
```

- `error > 0` → el modelo cobró de más.
- `error < 0` → el modelo cobró de menos.

Un vector de errores por cada café del dataset.

---

# Paso 3 — calcular gradientes.

```python
grad_slope     = 2 * np.mean(error * x_scaled)
grad_intercept = 2 * np.mean(error)
```

Estos valores vienen **directo** de derivar el MSE.

Te dicen cómo cambia el error si mueves la pendiente o el intercepto.

---

# Intuición del gradiente.

- Si $\partial J/\partial m > 0$ → subir $m$ aumenta el error → **bajamos** $m$.
- Si $\partial J/\partial m < 0$ → subir $m$ reduce el error → **subimos** $m$.

Por eso la actualización en código es `m -= alpha * grad`.

Siempre vamos hacia donde el error baja.

---

# Paso 4 — actualizar parámetros.

```python
slope     -= learning_rate * grad_slope
intercept -= learning_rate * grad_intercept
```

`learning_rate` controla **el tamaño del paso**:

- muy chico → aprende lentísimo.
- muy grande → puede oscilar o divergir.

---

# Paso 5 — guardar el MSE.

```python
losses.append(mean_squared_error(y, slope * x_scaled + intercept))
```

Sirve para **graficar el entrenamiento**.

Si la curva baja y se aplana, la optimización está convergiendo sobre los datos de entrenamiento.

---

<!-- _class: chart -->

# El costo sí baja.

![Curva del MSE durante gradient descent](../outputs/coffee_training_loss.png)

---

# ¿Qué guardamos al final?

```python
TrainedLine(
    slope_scaled=slope,
    intercept_scaled=intercept,
    x_mean=x_mean,
    x_std=x_std,
)
```

Los parámetros aprendidos **y la escala usada**.

Así podemos predecir en ml reales, no solo en datos escalados.

---

<!-- _class: chart -->

# La recta optimizada.

![Recta aprendida sobre los datos de juguete](../outputs/coffee_regression_fit.png)

---

<!-- _class: formula compact -->
<!-- _header: "" -->
<!-- _footer: "" -->

## Resultado con gradient descent

$$\widehat{\text{precio}} = 0.0292 \cdot \text{tamaño}_{ml} + 3.6357$$

$$\text{MSE inicial}=185.1911
\qquad
\text{MSE final}=0.0508$$

Para un vaso de 350 ml: $\widehat{\text{precio}} = \text{S/ }13.84$.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 7</p>

# Y ahora sí: `.fit()`

<p>Comparamos dos caminos hacia el mismo objetivo de mínimos cuadrados.</p>

---

# La librería que todos usan.

```python
from sklearn.linear_model import LinearRegression

modelo = LinearRegression().fit(X, y)
```

`LinearRegression` minimiza la suma de residuales al cuadrado. El MSE solo divide esa suma entre $n$, por lo que ambos objetivos tienen el **mismo mínimo**.

---

<!-- _class: split -->

# Mismo objetivo, algoritmos distintos.

<div class="cols">
<div>

### Nuestro código

- Gradient descent iterativo.
- Learning rate: 0.05.
- 200 actualizaciones.
- $m=0.0292$, $b=3.6357$.

</div>
<div>

### Scikit-learn

- Resuelve mínimos cuadrados con álgebra lineal.
- No ejecuta nuestro bucle.
- $m=0.0292$, $b=3.6357$.

</div>
</div>

---

<!-- _class: takeaway -->

# El algoritmo de optimización puede cambiar.
# El **objetivo** determina qué solución buscamos.
# Aquí, ambos caminos llegan a la misma recta.

---

<!-- _class: chapter -->

<p class="tag">Capítulo 8</p>

# ¿Cuándo falla
# una recta?

<p>Saber cuándo NO usar el modelo es tan importante como saber implementarlo.</p>

---

<!-- _class: compact -->

# Lo que puede salir mal.

- **Relación no lineal** → ninguna recta sirve.
- **Outliers** → un punto extremo tuerce toda la recta.
- **Pocos datos** → parámetros inestables y poca evidencia para generalizar.
- **Variables omitidas** → falta información clave.
- **Extrapolación** → predecir fuera del rango entrenado.
- **Correlación ≠ causalidad** → siempre.

> El MSE mostrado aquí es de entrenamiento; todavía no mide desempeño en datos nuevos.

---

<!-- _class: takeaway -->

# Una regresión lineal no adivina.
# Encuentra la recta que **reduce el error**.
# El criterio lo pones tú.

---

<!-- _class: cover -->
<!-- _paginate: false -->

## Próximo episodio

# Train/test y generalización.

¿La recta aprendió una relación útil o solo ajustó los datos que ya vio?

Suscríbete. Trae café.
