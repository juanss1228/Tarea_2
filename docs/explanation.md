# Explicación del Método

La cuadratura Gaussiana calcula integrales por medio del cálculo de pesos y puntos de muestreo que ya fueron calculados previamente. Estos valores los obtenemos importándolos por medio de librerías que ya los tienen, y que los calculan utilizando las raíces de los polinomios de Legendre.
Estos nos dan las raíces necesarias para un intervalo de [-1, 1], pero es suficiente con utilizar una regla de 3 para reescalar los valores hasta el intervalo dado.
Seguidamente, la integral se calcula simplemente como la suma de w_k*f(x_k), donde k va de 1 hasta N. w_k son los pesos, y x_k son los puntos de muestreo.
