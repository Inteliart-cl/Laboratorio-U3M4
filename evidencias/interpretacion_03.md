# Delimitación visual

Se compararon círculos binarios de radio 25 en una imagen de 100 por 100 píxeles. IoU divide la intersección por la unión. Dice divide dos veces la intersección por la suma de las áreas. Con desplazamiento cero, ambos índices valen 1. A ocho píxeles, Dice vale 0,799 y a veinte cae a 0,505.

El experimento conserva la máscara real y desplaza la predicción. A 48 píxeles, parte del círculo sale de la imagen y la IoU cae a 0,005. Una mala delimitación puede dejar parte de un defecto sin inspeccionar o llevar a rechazar material sano. mIoU promedia IoU entre clases. mAP requiere detecciones con puntuaciones y un criterio de correspondencia.
