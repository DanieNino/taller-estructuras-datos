# LeetCode #20 - Valid Parentheses
class Solution:
    def isValid(self, s: str) -> bool:
        pila = []                                  # Pila de símbolos abiertos
        pares = {")": "(", "]": "[", "}": "{"}     # Cierre -> su apertura
        for c in s:                                # Recorre cada carácter
            if c in pares:                         # Si es de cierre
                if not pila or pila.pop() != pares[c]:  # No hay pareja o no coincide
                    return False
            else:                                  # Si es de apertura
                pila.append(c)                     # Se apila
        return not pila                            # Válido si no sobró nada
