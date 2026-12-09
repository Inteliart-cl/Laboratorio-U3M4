# Segmentación de clientes

Se agruparon 300 clientes por frecuencia_normalizada y gasto_normalizado. K-Means se ajustó con diez inicializaciones y semilla 42. Silhouette mide cohesión y separación usando las características. La homogeneidad mide la pureza de cada grupo y la completitud indica si los miembros de una clase quedan juntos. Estas dos últimas usan segmento_referencia solo al evaluar.

Al variar k entre 2 y 5, k=3 alcanzó la mayor Silhouette (0,696) y tanto la homogeneidad como la completitud llegaron a 0,953. Con cinco grupos la homogeneidad apenas subió a 0,956, pero la completitud cayó a 0,684. Tres segmentos ofrecen la mejor base de estas pruebas para diseñar campañas sin fragmentar perfiles similares.
