
N = 12                                   # Número de lista
CAPACIDAD_MAX = (N % 4) + 3              # % es el módulo (residuo): 0 + 3 = 3


class ColaLotes:                         # Clase propia que representa la Cola
    def __init__(self, capacidad):       # Constructor: se ejecuta al crear la cola
        self._capacidad = capacidad      # Máximo de lotes permitidos
        self._items = []                 # Lista interna (encapsulada con _)

    def esta_vacia(self):                # ¿No hay lotes?
        return len(self._items) == 0     # True si el tamaño es 0

    def esta_llena(self):                # ¿Ya no cabe nada más?
        return len(self._items) == self._capacidad  # True si llegó al máximo

    def tamano(self):                    # Cantidad actual de lotes
        return len(self._items)          # Devuelve la longitud

    def enqueue(self, lote):             # Insertar al FINAL de la cola
        if self.esta_llena():            # Primero se valida el espacio
            raise OverflowError("OVERFLOW: la cola está llena, no se puede agregar otro lote.")
        self._items.append(lote)         # Se agrega al final

    def dequeue(self):                   # Retirar el del FRENTE (el más antiguo)
        if self.esta_vacia():            # Primero se valida que haya algo
            raise IndexError("UNDERFLOW: la cola está vacía, no hay lotes para despachar.")
        return self._items.pop(0)        # Saca y devuelve la posición 0

    def peek(self):                      # Consultar el frente SIN retirarlo
        if self.esta_vacia():            # Si no hay nada que mirar
            raise IndexError("La cola está vacía: no hay próximo lote.")
        return self._items[0]            # Devuelve el primero

    def listar(self):                    # Para mostrar el inventario
        return list(self._items)         # Devuelve una COPIA (protege la original)


def mostrar_menu():                      # Imprime las opciones
    print("\n===== CARNICERÍA - INVENTARIO DE LOTES =====")  # Título
    print("1. Agregar lote")                       
    print("2. Despachar lote más antiguo")        
    print("3. Ver próximo lote ")                
    print("4. Ver estado del inventario")                     
    print("5. Salir")                                        


def pedir_lote():                        # Pide y valida los datos de un lote
    nombre = input("Nombre del corte: ").strip()  # strip quita espacios sobrantes
    if not nombre:                       # No se acepta un nombre vacío
        raise ValueError("El nombre no puede estar vacío.")
    texto = input("Peso en kg: ").strip().replace(",", ".")  # Acepta 2,5 o 2.5
    try:                                 # Intenta convertir a número
        peso = float(texto)              # Texto -> decimal
    except ValueError:                   # Si escribió letras
        raise ValueError("El peso debe ser un número.")
    if not 0 < peso < float("inf"):      # Rechaza negativos, cero, nan e inf
        raise ValueError("El peso debe ser un número mayor que cero.")
    return {"nombre": nombre, "peso": peso}  # El lote es un diccionario


def texto_lote(lote):                    # Da formato legible a un lote
    return f"{lote['nombre']} - {lote['peso']} kg"  # f-string


def main():                              # Programa principal
    cola = ColaLotes(CAPACIDAD_MAX)      # Se crea la cola con capacidad 3
    while True:                          # El menú se repite hasta salir
        mostrar_menu()                   # Muestra las opciones
        opcion = input("Seleccione una opción: ").strip()  # Lee la elección
        try:                             # Los errores se capturan abajo
            if opcion == "1":            # AGREGAR
                if cola.esta_llena():    # Si está llena no se piden datos
                    cola.enqueue(None)   # Lanza el error de Overflow
                lote = pedir_lote()      # Pide los datos
                cola.enqueue(lote)       # Lo inserta al final
                print("Agregado:", texto_lote(lote))
            elif opcion == "2":          # DESPACHAR
                print("Despachado:", texto_lote(cola.dequeue()))
            elif opcion == "3":          # CONSULTAR FRENTE
                print("Próximo a despachar:", texto_lote(cola.peek()))
            elif opcion == "4":          # ESTADO
                print(f"Lotes: {cola.tamano()} de {CAPACIDAD_MAX}")
                for i, lote in enumerate(cola.listar(), start=1):  # Numera desde 1
                    print(f"  {i}. {texto_lote(lote)}")
            elif opcion == "5":          # SALIR
                print("Programa finalizado.")
                break                    # Rompe el ciclo
            else:                        # Cualquier otra entrada
                print("Opción no válida. Elija de 1 a 5.")
        except (OverflowError, IndexError, ValueError) as error:  # Errores esperados
            print(f"[AVISO] {error}")    # Se informa y el programa continúa


if __name__ == "__main__":               
    main()                               
