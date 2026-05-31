class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # 1. Реверсування списку
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    # 2. Сортування вставками
    def sort(self):
        if not self.head or not self.head.next:
            return
        sorted_list = None
        current = self.head
        while current:
            next_node = current.next
            # Вставка вузла у відсортований список
            if not sorted_list or sorted_list.data >= current.data:
                current.next = sorted_list
                sorted_list = current
            else:
                temp = sorted_list
                while temp.next and temp.next.data < current.data:
                    temp = temp.next
                current.next = temp.next
                temp.next = current
            current = next_node
        self.head = sorted_list

# 3. Об'єднання двох відсортованих списків
def merge_sorted_lists(list1, list2):
    dummy = Node()
    tail = dummy
    p1 = list1.head
    p2 = list2.head
    while p1 and p2:
        if p1.data < p2.data:
            tail.next, p1 = p1, p1.next
        else:
            tail.next, p2 = p2, p2.next
        tail = tail.next
    tail.next = p1 or p2
    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list

# Приклад використання:
llist = LinkedList()
llist.insert_at_beginning(5)
llist.insert_at_beginning(1)
llist.insert_at_beginning(10)
print("Початковий список:")
llist.print_list()

llist.reverse()
print("Реверсований список:")
llist.print_list()

llist.sort()
print("Відсортований список:")
llist.print_list()