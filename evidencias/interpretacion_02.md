# Retrasos e incidencias

Pedidos contiene 73 retrasos de 400 (18,25 %). Incidencias contiene 110, 111 y 109 casos en las clases 0, 1 y 2. Con regresión logística y prueba estratificada del 30 %, el umbral 0,5 produjo 93 TN, 5 FP, 4 FN y 18 TP. Precisión 0,783 significa que 18 de 23 alertas eran retrasos. Recall 0,818 mide la fracción detectada y F1 0,800 combina ambas métricas. ROC-AUC 0,929 mide la capacidad de ordenar por riesgo.

Con las mismas probabilidades, el umbral 0,3 elevó las falsas alarmas de 5 a 7 sin detectar más retrasos. A 0,7 hubo una falsa alarma y ocho omisiones. Si omitir un retraso grave cuesta más que revisar una alerta, 0,5 resulta preferible a 0,7 en esta prueba. En incidencias, la clase 2 alcanzó la mayor precisión (0,89), aunque se omitieron 8 de 33 casos. Las clases 0 y 1 se confundieron seis veces en cada sentido.
