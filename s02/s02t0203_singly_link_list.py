# Importando nodo
from s02t0201_linked_list import Node


# Creando la clase de una lista enlazada
class SinglyLinkList:

    # Constructor
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Búsqueda de datos en la lista
    def search(self, data):
        current = self.head

        while current:
            if current.data == data:
                return current.data
            current = current.next

        return None

    # Método de inserción al final
    def append(self, data):

        # Crear nodo
        new_node = Node(data)

        # Si existe tail
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node

        # Lista vacía
        else:
            self.head = new_node
            self.tail = new_node

        self.size += 1

    # Insertar en una posición específica

#Borrando el primerelemento de la lista
def delete_first_node(self):

#Borrando el ultimo elemto de la lista
    def delete_last_node(self):
    #Si la lista esta vacia no puede estar vacia
        if self.head is None:
            print("Lista vacia no puedo eliminar el ultimo ndfo")
        return None
    #Si la lista tiene un elemento
    if self.head.next is None:
        deleted_data = self.head.data
        self.head = None
        self.tail = None
        self.size -= 1
        return deleted_data
    #Esta lista esta vacia
    if self.head is None:
        print("lista vacia no se puede eliminar Nodo")
    return None 
    delete_data = self.head.data 
    self.head = self.head.next 
    #Quedo la lista vacia ahora
    if self.head is None:
        self.tail = None
    #Actualizando prpiedad size
    self.size -= 1
    #Retornamos el dato del nodo que borramos
    return delet.data 
    def append_at_location(self, data, index):

        if index < 1 or index > self.size + 1:
            raise IndexError(f"Índice {index} fuera de rango")

        new_node = Node(data)

        # Insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            self.size += 1
            return

        current = self.head
        prev = None
        position = 1

        # Recorrido hasta la posición deseada
        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # Insertar al final
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Insertar en posición intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1
    return deleted_data
#Cuando la lista tiene mas de un nodo 
    current = self.head
    #Recorremos
    while current.next.next:
        current = current.next
        delete.data = current.next.data
        current.next = None
        self.tail = current
        sel.size -=1
    return 

    # Función para imprimir la lista
    def print_list(self):
        current = self.head

        while current:
            print(current.data)
            current = current.next


# Función principal
def main():

    # Crear lista enlazada
    my_list = SinglyLinkList()

    # Agregar elementos
    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("sugar")
    my_list.append("Eggs")

    #Borrando el primer nodo de la lista
    my_list.delete_first_node()

    print("Lista original:")
    my_list.print_list()

    print("\n---- Insertando dato intermedio ----")

    my_list.append_at_location("salt", 2)

    my_list.print_list()

    # Probando búsqueda
    print("\n---- Búsqueda ----")

    data_to_search = ["salt", "pepers", "sugar"]

    for data in data_to_search:
        found_value = my_list.search(data)

        if found_value:
            print(f"Se encontró en la lista: {found_value}")
        else:
            print(f"Elemento no encontrado: {data}")


# Punto de entrada
if __name__ == "__main__":
    main()