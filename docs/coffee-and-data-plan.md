# Coffee and Data: plan inicial del canal

## Tema central

Coffee and Data es un canal para explicar análisis de datos desde cero con ejemplos de café: precios, tamaños, ventas, preferencias, calidad, extracción, reseñas y consumo.

La tesis del canal:

> Entender datos no es solo ejecutar `.fit()`. Es saber qué pregunta haces, qué modelo estás usando, qué matemática lo sostiene y cuándo puede fallar.

## Objetivo

Crear contenido para público joven hispanohablante que quiere entrar a análisis de datos, ciencia de datos o IA sin quedarse en recetas de librerías.

El canal debe lograr tres cosas:

- Hacer que la matemática se sienta útil.
- Mostrar código real, pero explicado paso a paso.
- Conectar cada concepto con una situación concreta de café.

## Audiencia

Público principal:

- Jóvenes de 16 a 28 años.
- Estudiantes, autodidactas o personas entrando a data.
- Hispanohablantes que conocen Python básico o están empezando.
- Personas que han visto tutoriales de `pandas`, `sklearn` o IA, pero no entienden qué pasa debajo.

Dolores de la audiencia:

- "Puedo copiar código, pero no sé explicar el modelo."
- "La matemática me parece abstracta."
- "Uso `.fit()`, pero no sé qué aprende el algoritmo."
- "No sé cómo conectar gráficos, fórmulas y decisiones reales."

## Promesa editorial

Formato fijo:

1. Pizarra: intuición, gráfico mental y matemática mínima.
2. Datos: caso de café con una pregunta concreta.
3. Código: implementación from scratch.
4. Librería: comparación con herramienta profesional.
5. Criterio: errores comunes, límites y decisión final.

Frase de identidad:

> Primero lo entendemos en pizarra, luego lo construimos en código y recién después usamos la librería.

## Posicionamiento

Nombre recomendado: Coffee and Data.

Subtítulo recomendado:

> Análisis de datos sin caja negra, explicado con café.

Alternativas para secciones:

- No Solo Fit: algoritmos explicados desde cero.
- Pizarra, Café y Código: episodios principales.
- Datos Con Café: casos exploratorios.
- El Error Del Modelo: errores comunes, métricas y malas interpretaciones.
- Mini Sorbo De Data: shorts de 30 a 60 segundos.

## Hallazgos de research

- Pew Research Center reportó que, en una encuesta a adolescentes de Estados Unidos realizada del 25 de septiembre al 9 de octubre de 2025, YouTube fue una de las plataformas más usadas diariamente por teens, con 76% de uso diario. Es una señal fuerte de que YouTube sigue siendo una plataforma adecuada para educación joven, aunque el dato debe validarse con audiencia hispanohablante propia.
- YouTube Blog publicó el 13 de agosto de 2025 que creadores Gen Z resaltan comunidades más interactivas, visuales y auténticas. Para Coffee and Data, esto favorece formatos con preguntas, encuestas, comentarios analizados y datasets propuestos por la audiencia.
- World Economic Forum, en enero de 2025, señaló crecimiento en demanda de habilidades de IA, big data y pensamiento analítico. Esto respalda un canal que enseña fundamentos y no solo herramientas.

## Pilares de contenido

### 1. Análisis desde cero

Explicar modelos clásicos antes de usar librerías.

Temas:

- Regresión lineal.
- Regresión múltiple.
- Regresión logística.
- K-means.
- Árboles de decisión.
- Validación train/test.
- Overfitting.
- Métricas.

### 2. Matemática útil

Cada fórmula debe responder una pregunta práctica.

Ejemplos:

- Pendiente: cuánto cambia el precio si aumenta el tamaño del café.
- Intercepto: precio base aproximado.
- Residual: cuánto se equivocó el modelo en una observación.
- MSE: qué tan caro es equivocarse mucho.
- Gradiente: hacia dónde mover los parámetros para reducir error.

### 3. Datos de café

Usar café como contexto narrativo repetible.

Ideas de datasets:

- Tamaño del vaso vs precio.
- Tiempo de extracción vs sabor percibido.
- Temperatura vs calificación.
- Hora del día vs ventas.
- Precio vs rating de cafeterías.
- Cantidad de cafeína vs tipo de bebida.
- Reseñas de cafeterías para análisis de texto.

### 4. Caja negra abierta

Siempre cerrar con:

- Qué aprendió el modelo.
- Qué no aprendió.
- Qué supuestos está haciendo.
- Dónde puede fallar.
- Qué decisión podría tomar una persona con ese análisis.

## Primera temporada recomendada

### Episodio 1: Optimización y gradient descent con regresión lineal

Pregunta:

> ¿Cómo encuentra un algoritmo la pendiente y el intercepto que minimizan el error?

Conceptos:

- Dataset de juguete explícito y scatterplot.
- Recta `y = mx + b`, predicción y error con signo.
- MSE como función de costo sobre datos de entrenamiento.
- Derivadas parciales y regla de la cadena.
- Gradient descent, learning rate y convergencia.
- Estandarización de `x` y conversión a la escala original.
- Comparación con scikit-learn: mismo objetivo, algoritmos distintos y mismo resultado en este caso.

Código:

- `src/coffee_linear_regression.py`

### Episodio 2: Train/test, residuales y generalización

Pregunta:

> ¿La recta aprendió una relación útil o solo ajustó los datos que ya vio?

Conceptos:

- Separación de datos.
- MSE de entrenamiento vs MSE de prueba.
- Análisis de residuales y outliers.
- Generalización y leakage.

### Episodio 3: Regresión múltiple

Pregunta:

> ¿El precio depende solamente del tamaño?

Conceptos:

- Múltiples variables.
- Variables numéricas y categóricas.
- Interpretación de coeficientes.
- Colinealidad.

### Episodio 4: Cuándo la regresión lineal falla

Pregunta:

> ¿Cuándo una recta es una mala representación de los datos?

Conceptos:

- Relaciones no lineales.
- Outliers.
- Extrapolación.
- Correlación vs causalidad.

### Episodio 5: Regresión logística

Pregunta:

> ¿Podemos predecir una categoría, como “compraría” o “no compraría”?

Conceptos:

- Probabilidad.
- Función sigmoide.
- Clasificación binaria.
- Umbral de decisión.

### Episodio 6: K-means y segmentación

Pregunta:

> ¿Qué grupos de consumo aparecen sin etiquetas previas?

Conceptos:

- Distancias.
- Centroides.
- Asignación y actualización iterativa.
- Elección de `k`.

## Estructura del primer video

Título recomendado:

> Gradient descent desde cero: cómo una recta minimiza el error con datos de café

Duración sugerida:

- Video largo: 25 a 35 minutos.
- Short derivado: 30 a 60 segundos por concepto.

Guion:

1. Hook: "Hoy veremos cómo un algoritmo encuentra los parámetros que minimizan el error."
2. Datos: presentar nueve valores de juguete y aclarar que no son observaciones reales.
3. Visualización: mirar la nube de puntos antes de proponer el modelo.
4. Modelo: `precio = pendiente * tamaño + intercepto`.
5. Objetivo: definir el error y el MSE de entrenamiento.
6. Matemática: derivar los gradientes con la regla de la cadena.
7. Optimización: aplicar la regla de actualización de gradient descent.
8. Código from scratch: aprender pendiente e intercepto desde cero.
9. Evidencia: mostrar la curva del costo y la recta optimizada.
10. Comparación: explicar que scikit-learn usa otro algoritmo para el mismo objetivo y obtiene la misma recta en este ejemplo.
11. Cierre: distinguir ajuste de entrenamiento y generalización.

## Miniaturas y títulos

Líneas visuales:

- Fondo: mesa, café, laptop o pizarra.
- Elemento principal: nube de puntos y recta.
- Texto corto: "No Solo .fit()".
- Color base: café oscuro, crema, verde acento o azul técnico. Evitar que todo sea marrón.

Títulos:

- "No uses `.fit()` sin entender esto"
- "Regresión lineal desde cero con café"
- "La recta que aprende de tus datos"
- "MSE explicado con precios de café"
- "Gradient descent: cómo baja el error"

## Shorts derivados

- ¿Qué es un gradiente?
- ¿Qué significa la pendiente?
- ¿Por qué usamos MSE?
- ¿Qué hace el learning rate?
- ¿Por qué restamos el gradiente?
- ¿Qué hace `.fit()`?
- ¿Por qué el optimizador puede cambiar y el resultado coincidir?

## Checklist de producción

Antes de grabar:

- Tener pregunta central.
- Tener dataset simple.
- Tener gráfico inicial.
- Tener fórmula mínima.
- Tener código que corre de principio a fin.
- Tener una advertencia sobre límites del modelo.

Durante la grabación:

- Empezar con problema real, no con fórmula.
- Mostrar la gráfica antes del código.
- Nombrar cada variable con lenguaje humano.
- Evitar saltos grandes entre matemática y Python.
- Repetir la tesis: la librería automatiza pasos, no hace magia.

Después de grabar:

- Publicar código en GitHub.
- Fijar comentario con dataset y repositorio.
- Pedir a la audiencia un nuevo dataset de café.
- Convertir un concepto del video largo en short.

## Criterios de éxito

Primeras 4 semanas:

- Publicar 1 video largo y 3 shorts.
- Medir retención en los primeros 30 segundos.
- Medir comentarios con dudas técnicas reales.
- Validar si gusta más la pizarra, el código o el caso de café.

Primeros 3 meses:

- Completar la primera temporada.
- Tener repositorio con código por episodio.
- Crear una plantilla fija para videos.
- Reutilizar comentarios de audiencia como futuros datasets.

## Riesgos

- Demasiada teoría: resolver con ejemplos visuales y datos concretos.
- Demasiado código: volver siempre a la pregunta de negocio.
- Dataset muy artificial: empezar simple, pero luego usar datos reales o recolectados.
- Ritmo lento para público joven: alternar pizarra, visualización y código cada pocos minutos.
- Café demasiado decorativo: hacer que el café sea dato, no solo estética.

## Próximos pasos

1. Grabar el episodio piloto con la presentación de `slides/coffee-and-data-regresion-lineal.md`.
2. Ejecutar `src/coffee_linear_regression.py` y usar los gráficos generados en el video.
3. Publicar el código junto con el video.
4. Convertir el episodio en 3 shorts: gradiente, learning rate y comparación de optimizadores.
5. Pedir a la audiencia datos reales de cafeterías para el siguiente episodio.

## Fuentes

- [Pew Research Center - Teens, Social Media and AI Chatbots 2025](https://www.pewresearch.org/wp-content/uploads/sites/20/2025/12/PI_2025.12.09_Teens-Social-Media-AI_REPORT.pdf)
- [YouTube Blog - How to win over Gen Z viewers according to creators](https://blog.youtube/culture-and-trends/gen-z-creators/)
- [World Economic Forum - Future of Jobs Report 2025 press release](https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/)
