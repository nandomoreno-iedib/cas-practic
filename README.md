# Caso práctico: predicción de bajas de clientes (churn)

Proyecto del módulo 5073 · Programación de IA (IEDIB).

- Modelo: regresión logística con scikit-learn
- Servicio web con Flask en `/predict` (puerto 8000)
- Entorno: Conda (`environment.yml`)

## Cómo ejecutarlo
1. `conda env create -f environment.yml`
2. `conda activate cas-practic`
3. `python churn_predict_app.py`
4. Ejecutar `notebooks/client.ipynb`