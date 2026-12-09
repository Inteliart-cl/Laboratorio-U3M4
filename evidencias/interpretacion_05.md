# Revisión de operaciones

Isolation Forest usó importe, frecuencia y horario relativos de 300 operaciones. La etiqueta anomalia_real se reservó para evaluar. Con contamination=0,05 hubo 14 detecciones y una falsa alarma. Con 0,10 hubo 27 detecciones, tres falsas alarmas y tres omisiones.

Al subir de 0,10 a 0,15 sobre las mismas operaciones se revisan 45 casos en vez de 30. Se recuperan las tres anomalías restantes a cambio de doce falsas alarmas adicionales. Conviene aceptar esas quince revisiones si el beneficio esperado de recuperar tres casos supera su costo total. Las tasas provienen de las mismas operaciones usadas para ajustar el modelo. Hace falta evaluar operaciones nuevas para estimar el rendimiento futuro.
