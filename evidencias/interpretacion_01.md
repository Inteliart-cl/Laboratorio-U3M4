# Ventas semanales

En 240 semanas sintéticas se predijo ventas_unidades a partir de publicidad_clp_miles, visitas y precio_miles. Con semilla 42 se entrenó en 180 registros y se evaluó en 60. La regresión lineal obtuvo MAE 89,108 y RMSE 105,872 unidades. El MSE de 11.208,940 unidades² da más peso a errores grandes. El MAPE de 35,333 % expresa el error absoluto relativo medio y R² de 0,898 indica la proporción de variación explicada en prueba.

Al subir alpha de 100 a 1000 sobre los mismos registros, el MAE de Ridge pasó de 89,192 a 89,972. La mayor penalización empeoró las cinco métricas. Sobreestimar las ventas inmoviliza inventario y subestimarlas expone a quiebres de stock. El MAE mide magnitud media y por sí solo no fija un stock de seguridad.
