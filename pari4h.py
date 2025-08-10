class Node:
    def __init__(self, val):
        self.data = val
        self.next = None

def pairwiseSwap(head):

    if head is None or head.next is None:
        return

    head.data, head.next.data = head.next.data, head.data

    pairwiseSwap(head.next.next)

def printList(head):
    curr = head
    while curr:
        print(curr.data, end=" ")
        curr = curr.next
    print()

if __name__ == "__main__":

    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)
    head.next.next.next.next = Node(5)
    head.next.next.next.next.next = Node(6)

    pairwiseSwap(head)
    
    printList(head)
