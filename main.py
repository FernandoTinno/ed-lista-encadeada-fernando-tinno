class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def insert_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def insert_end(self, value):
        if self.head:
            pointer = self.head
            while pointer.next:
                pointer = pointer.next
            pointer.next = Node(value)
        else:
            self.head = Node(value)
        self._size += 1

    def remove(self, value):
        if self.is_empty():
            print("The list is empty.")
            return False

        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            return True

        pointer = self.head
        while pointer.next and pointer.next.data != value:
            pointer = pointer.next

        if pointer.next:
            pointer.next = pointer.next.next
            self._size -= 1
            return True
        
        print(f"Value {value} not found in the list.")
        return False

    def search(self, value):
        pointer = self.head
        while pointer:
            if pointer.data == value:
                return True
            pointer = pointer.next
        return False

    def print_list(self):
        if self.is_empty():
            print("The list is empty.")
            return
        
        elements = []
        pointer = self.head
        while pointer:
            elements.append(str(pointer.data))
            pointer = pointer.next
            
        print(" -> ".join(elements))


if __name__ == "__main__":
    linked_list = LinkedList()
    
    print(f"Is the list empty? {linked_list.is_empty()}")
    
    linked_list.insert_end(5)
    linked_list.insert_end(7)
    linked_list.insert_beginning(3)
    linked_list.insert_end(9)
    
    print("List after insertions:")
    linked_list.print_list()
    print(f"List size: {linked_list.size()}")
    
    print(f"Searching for number 7: {linked_list.search(7)}")
    print(f"Searching for number 10: {linked_list.search(10)}")
    
    linked_list.remove(5)
    print("List after removing 5:")
    linked_list.print_list()
    print(f"New list size: {linked_list.size()}")