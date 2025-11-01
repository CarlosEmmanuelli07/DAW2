##    10. Usa lambda para calcular el doble de los números pares de una lista.
## creamos la lista.
l = [3, 4, 3, 54, 5, 54,3, 2, 4, 5, 7, 8, 3, 2, 4, 5, 7]

##Realizamos la función lambda
l2 = list(map(lambda n: n*2, filter(lambda n: n % 2 == 0)))

## Imprimimos la lista
print(l2)