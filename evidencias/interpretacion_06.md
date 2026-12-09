# Optimización y decisión

Se reservaron 100 de los 400 pedidos como prueba final. En los otros 300 se evaluaron seis combinaciones de C y pesos de clase con cuatro pliegues estratificados. El Pipeline ajustó StandardScaler dentro de cada pliegue. Para la regresión logística de referencia con C=1 y pesos uniformes, el F1 medio fue 0,6284.

Reducir C a 0,1 manteniendo pesos uniformes bajó F1 a 0,5476. Con el mismo C, equilibrar los pesos lo elevó a 0,6816. La configuración elegida por validación alcanzó ROC-AUC 0,930 en prueba, precisión 0,55 y recall 0,89 para retrasos. Se mantiene la misma familia de modelos y el mismo costo básico de predicción. La mayor cobertura debe justificar el costo de revisar alertas. Para opciones de rendimiento similar elegiría la más barata y explicable.
