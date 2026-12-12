


- **Nombre:** Daniel Felipe Niño Mejía
- **Número de lista:** 12
- **Valor de N:** 12

## Capacidad máxima
`capacidadMax = (N mod 4) + 3 = (12 mod 4) + 3 = 0 + 3 = 3 elementos`

## Escenario
Control de inventario de lotes de carne en una carnicería. Cada lote tiene un nombre de corte y un peso en kg.

## Estructura elegida: Cola (FIFO)
FIFO significa *First In, First Out*: el primero en entrar es el primero en salir.

**¿Por qué para productos perecederos?** 
La carne se deteriora con el tiempo. La cola obliga a despachar primero el lote que ingresó antes, lo que reduce pérdidas. Una pila (LIFO) despacharía el más reciente y dejaría envejecer los antiguos. Se asume que el orden de llegada coincide con la antigüedad del producto; si cada lote tuviera una fecha de vencimiento distinta, convendría una cola de prioridad.

## Archivos
- `simulador_carniceria.py`
- `valid_parentheses.py`
- `reverse_linked_list.py`
- `imagenes`



### Overflow (intento de agregar un 4.º lote)
![Overflow](imagenes/Overflow.png)

### Underflow (despachar con la cola vacía)
![Underflow](imagenes/Underflow.png)

## Retos de LeetCode

### Valid Parentheses (#20)
Usa una **pila**: cada símbolo de apertura se apila y cada cierre debe coincidir con el último apilado.
- **Tiempo: O(n).** Recorre la cadena una vez y cada operación de pila es O(1).
- **Espacio: O(n).** En el peor caso (por ejemplo `((((`) todos los caracteres quedan en la pila.

<!-- INSERTAR CAPTURA: sube leetcode20.png a la carpeta imagenes -->
![Accepted #20](imagenes/leetcode20.png)

### Reverse Linked List (#206)
Recorre la lista e invierte la dirección de cada enlace con tres referencias.
- **Tiempo: O(n).** Visita cada nodo una sola vez.
- **Espacio: O(1).** Solo usa variables auxiliares, sin importar el tamaño de la lista.

<!-- INSERTAR CAPTURA: sube leetcode206.png a la carpeta imagenes -->
![Accepted #206](imagenes/leetcode206.png)
