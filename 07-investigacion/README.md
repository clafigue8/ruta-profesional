# 07 · Mi investigación

## Simulador fotovoltaico con machine learning
Desarrollé un simulador web de sistemas fotovoltaicos aislados que integra seis funciones de machine learning en un simulador web de sistemas fotovoltaicos aislados:

| Función | Método | Resultado preliminar |
|---|---|---|
| A. Diseño óptimo | Modelo sustituto k-NN (2,100 simulaciones, 6 climas de Honduras) | R² = 0.976; 98 % de decisiones correctas; unas 1,700 veces más rápido que la simulación |
| B. Zonas solares | PCA + k-means | 3 zonas solares en Honduras; perfil mensual coincide con NASA POWER (r = 0.96) |
| C. Diseño por riesgo | Monte Carlo (11 años reales + 150 sintéticos) | El diseño mínimo según el año típico cumple la meta solo en el 29 % de los años |
| D. Diagnóstico | Random forest (datos simulados) | 97.6 % de exactitud en 5 condiciones de operación |
| E. Calibración | Nelder–Mead con datos medidos (NREL PVDAQ) | CV(RMSE) horario de 13.3 % → 6.4 % |
| F. Pronóstico | Red neuronal vs. regresión lineal | La regresión lineal empata con la red (skill score ≈ 20 %) |

---

## 🎯 Meta: profundizar en cada técnica
Entender a fondo cada método que usé, poder explicar cada decisión e **implementar cada función en Python**.

Todo el plan se apoya en el mismo método:
1. **Aprender** el concepto (libro o curso).
2. **Reproducir** la función en Python con `scikit-learn`, `pvlib` o `scipy`.
3. **Comparar** con los números del simulador en JavaScript. Si no coinciden, investigar por qué.
4. **Explicar** la función en un video de 3 minutos, en voz alta, como si te preguntara un jurado. Así practicas también hablar en público.

### Cómo usar la IA para aprender (y no solo para que haga el trabajo)
- ✅ Pide **explicaciones**: "¿Por qué k-NN y no un random forest aquí?", "Explícame la validación cruzada con un ejemplo".
- ✅ Escribe tú el código primero. Después pide que **revise** tu código y te diga qué está mal, **sin darte la solución**.
- ✅ Pide que te **haga preguntas tipo examen** sobre tu investigación.
- ❌ Evita pedir "escríbeme el código completo" mientras estás aprendiendo.

---

## 🗺️ Plan por etapas

### Etapa 1 · Meses 1-3 (junto con la Fase 0)
Mientras aprendes Python con CS50P, haz estos mini-ejercicios con tu propio tema:
- [ ] **Semana 4:** función en Python que calcule `r_PV`, `r_B` y `r_w` (ecuación 1 de tu investigación).
- [ ] **Semana 7** (clase de File I/O): leer un archivo CSV de PVGIS y calcular la irradiación mensual.
- [ ] **Semana 9:** calcular a mano la LOLP de una lista de años (ecuación 4).
- [ ] **Proyecto final de CS50P:** un **mini-simulador horario de un sistema FV aislado** (generación − demanda → estado de la batería → horas sin servicio). Es la base de todo tu simulador, en tu propio código.

### Etapa 2 · Meses 4-6: herramientas + funciones A y B
- [ ] Aprender `numpy`, `pandas` y `matplotlib` (Kaggle Learn: Pandas, Data Visualization).
- [ ] Modelar el sistema con `pvlib` y comparar con tu simulador (PVEducation como teoría).
- [ ] Teoría: ISLP, capítulos 2, 3 y 5 (regresión, k-NN, validación cruzada).
- [ ] **Reproducir la función A:** modelo sustituto con `KNeighborsRegressor` y `cross_val_score`.
- [ ] Teoría: ISLP, capítulo 12 (PCA y clustering).
- [ ] **Reproducir la función B:** zonas solares con `PCA` + `KMeans` + `silhouette_score`.

### Etapa 3 · Meses 7-9: funciones C, D y E
- [ ] Teoría: probabilidad y bootstrap (Seeing Theory · ISLP, capítulo 5).
- [ ] **Reproducir la función C:** Monte Carlo con `numpy` (P50, P90, LOLP).
- [ ] Teoría: árboles y random forest (ISLP, capítulo 8).
- [ ] **Reproducir la función D:** `RandomForestClassifier` + matriz de confusión.
- [ ] **Reproducir la función E:** calibración con `scipy.optimize.minimize(method="Nelder-Mead")`.

### Etapa 4 · Meses 10-12: función F y cierre
- [ ] Teoría: redes neuronales (Google ML Crash Course) y fuga de información en series de tiempo.
- [ ] **Reproducir la función F:** regresión lineal vs. `MLPRegressor` con skill score.
- [ ] Escribir un informe de validación: tabla de "JavaScript vs. Python" para cada función.
- [ ] Documentar en este repositorio el código y los resultados en Python.

---

## ✅ Estado por función
| Función | Entiendo la teoría | La reproduje en Python | Coincide con JS | Video explicándola |
|---|---|---|---|---|
| A. Diseño óptimo | ⬜ | ⬜ | ⬜ | ⬜ |
| B. Zonas solares | ⬜ | ⬜ | ⬜ | ⬜ |
| C. Riesgo | ⬜ | ⬜ | ⬜ | ⬜ |
| D. Diagnóstico | ⬜ | ⬜ | ⬜ | ⬜ |
| E. Calibración | ⬜ | ⬜ | ⬜ | ⬜ |
| F. Pronóstico | ⬜ | ⬜ | ⬜ | ⬜ |

Cuando termines una casilla, cámbiala por ✅.
