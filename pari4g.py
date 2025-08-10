class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def is_circular(head):
    if not head:
        return True

    temp = head

    while head and head.next != temp:
        head = head.next

    if not head or not head.next:
        return False

    return True

if __name__ == "__main__":
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)

    print("Yes" if is_circular(head) else "No")
    head.next.next.next.next = head
    print("Yes" if is_circular(head) else "No")
