# LeetCode #206 - Reverse Linked List
from typing import Optional


class ListNode:                          # LeetCode ya define esta clase
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        anterior = None                  # Lista ya invertida (empieza vacía)
        actual = head                    # Nodo que estamos procesando
        while actual:                    # Mientras queden nodos
            siguiente = actual.next      # Guarda el resto de la lista
            actual.next = anterior       # Invierte la flecha
            anterior = actual            # Avanza anterior
            actual = siguiente           # Avanza actual
        return anterior                  # Nueva cabeza
