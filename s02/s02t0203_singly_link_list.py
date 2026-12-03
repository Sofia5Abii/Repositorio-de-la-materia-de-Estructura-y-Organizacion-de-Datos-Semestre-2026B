# Importando nodo
from s02t0201_linked_list import Node


# Creando la clase de una lista enlazada
class SinglyLinkedList:
    # Constructor 
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Busqueda de datos en la lista 
    def search(self, data):
        if self.head is None:
            return None
        for value in self.head.iter():
            if value.lower() == data.lower():
                return value
        return None

    # Metodo de insercion de Nodo en la lista
    def append(self, data):
        # Creo el nodo 
        new_node = Node(data)
        #Si hay un tail el nuevo nodo pasa a ser el nuevo tail
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node

        # S ino hay un tail
        else:
            self.tail = new_node
            self.head = new_node
        # Se incrementa size en 1
        self.size += 1


        # Si la lista esta vacia,
        # apuntamos el head al nuevo nodo que se creo
        #if not self.head:
            #self.head = new_node
            #return
        # Si la lista no esta vacia, hay que recorrer el nodo
        # al final de la lista
        #Estableciendo el nodo actual como el primero de la lista
        # Current_node = self.head
        #while Current_node.next:
            #Current_node = Current_node.next

        #Current_node.next = new_node

    # Insertando en posicion media
    # [a ---> b ---> c] 0  4
    # [0  1  2]
    # size = 3
    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Indice {index} fuera de rango")

        # Crear un nuevo nodo
        new_node = Node(data)

        # Insertar al inicio
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail == None:
                self.tail = new_node
            # Incremento en 1 el tamaño
            self.size += 1
            return
        # Creando variables de control para las inserciones intermedias
        current = self.head
        prev = None
        Position = 1

        # Traversal (Recorrido)
        while current is not None and Position < index:
            prev = current
            current = current.next
            Position += 1
        # Llegando a la posicion
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Si llegamos a una posicion intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1
    # Borrando el primer elemento de la lista 
    def delete_first_node(self):
        # Esta la lista vacia
        if self.head is None:
            print("Lista vacia, no se puede eliminar nodo")
            return None
        deleted_data = self.head.data
        self.head = self.head.next
        #Quedo la lista vacia ahora?
        if self.head is None:
            self.tail = None
        # Actializando propiedad size
        self.size -= 1
        #Retornamos el dato del nodo que borramos
        return deleted_data

    def delete_last_node(self):
        # Si la lista esta vacia, no se puede borrar
        if self.head is None:
            print("Lista vacia, no puedo eliminar ultimo nodo")
            return None
        # Si la lista tiene solo un elemento
        if self.head.next is None:
            delete_data = self.head.data
            self.head = None
            self.tail = None
            self.size -= 1
            return delete_data
        # Cuando la lista tiene mas de un nodo
        current = self.head
        # Recorremos
        while current.next.next:
            current = current.next
        delete_data = current.next.data
        current.next = None
        self.tail = current
        self.size -= 1
        return delete_data

    # Eliminando un nodo por su valor
    def delete_by_value(self, value):
        # CASO 1: Si la lista esta vacia, no se puede eliminar nada
        if self.head is None:
            print("Lista vacia, no se puede eliminar nada")
            return None
        # CASO 2: Si el nodo a eliminar es el primer nodo
        if self.head.data == value:
            return self.delete_first_node()
        # CASO 3: Que el nodo a borrar esta en medio de la lista
        # Nos posicionamos en el primer nodo
        current = self.head
        # Iteramos
        while current.next and current.next.data != value:
            current = current.next
        # Si llegamos al final y no se encontro el valor
        if current.next is None:
            print(f"No se encontro el valor {value} en la lista")
            return None
        # Se se encontro el valor
        deleted_value = current.next.data
        current.next = current.next.next
        # SI el nodo a eliminarse es el ultimo, se debe actualizar el tail
        if current.next is None:
            self.tail = current
        self.size -= 1
        return deleted_value
        

    def print_list(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next


# ! Creo funcion principal
def main():
    #Creando una instancia de una lista enlazada
    My_List = SinglyLinkedList()
    #Agregamos elementos de la lista
    # My_List.append("Strong bread flour")
    # My_List.append("Fresh baker´s yeast")
    # My_List.append("Sugar")
    # My_List.append("Eggs")

    #Borrando el primer nodo de la lista
    del_value = My_List.delete_by_value("Strong bread flour")
    if del_value is not None:
        print(f"✅ Se borro exitosamente el valor {del_value}")
    else:
        print("No se encontro el valor a borar:")
    print("___________")
    # Borrando lista 
    My_List.delete_first_node()

    #Imprimiendo lista 
    My_List.print_list()

    print("\n---Insertando dato intermedio---")

    My_List.append_at_location("Salt", 2)

    My_List.print_list()

    # Probando la funcion de busqueda
    data_to_search = ["Salt", "Pepper", "Sugar"]
    for data in data_to_search:
        foud_value = My_List.search(data)
        if foud_value:
            print(f"✔Se encontro en la lista: {foud_value}")
        else:
            print(f"❌Elemento no encontrado: {data}")

    #Recorrer la lista 
    #for value in My_List.head.iter():
        #print(f"{value},")

    # 2 Coloco el codigo en ejcutable
    #test_node = Node("Prueba")
    #print(f"Valor del nodo: {test_node.data}")

# Evaluo el valor de __name__
if __name__ == "__main__":
    main()