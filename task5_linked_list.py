class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_begin(self, data):
        new = Node(data)
        new.next = self.head
        self.head = new
    
    def insert_end(self, data):
        new = Node(data)
        if not self.head:
            self.head = new
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new
    
    def delete(self, key):
        if not self.head:
            return
        if self.head.data == key:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next and curr.next.data != key:
            curr = curr.next
        if curr.next:
            curr.next = curr.next.next
    
    def search(self, key):
        curr = self.head
        while curr:
            if curr.data == key:
                return True
            curr = curr.next
        return False
    
    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

# Test
ll = LinkedList()
ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)
print("Original:", end=" ")
ll.display()

ll.insert_begin(5)
print("After insert 5:", end=" ")
ll.display()

ll.delete(20)
print("After delete 20:", end=" ")
ll.display()

print(f"Search 30: {'Found' if ll.search(30) else 'Not found'}")