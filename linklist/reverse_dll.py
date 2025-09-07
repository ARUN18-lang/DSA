class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
    
    def arr_to_list(self, arr):
        head = Node(arr[0])
        curr = head
        for node in range(1, len(arr)):
            new_node = Node(arr[node])
            new_node.prev = curr
            curr.next = new_node
            curr = new_node

        return head

    def reverse(self, head):
        curr = head
        stack = []

        while curr:
            stack.append(curr.data)
            curr = curr.next
        
        stack = stack[::-1]
        list = self.arr_to_list(stack)
        return self.print_list(list)

    def replace_reverse(self, head):
        temp = head
        stack = []
        while temp:
            stack.append(temp.data)
            temp = temp.next
        
        temp = head
        while temp:
            temp.data = stack[-1]
            stack.pop()
            temp = temp.next

        return head
    
    def inplace_reversal(self, head):
        temp = head
        
        while temp:
            last = temp.prev
            temp.prev = temp.next
            temp.next = last
            temp = temp.prev
        
        new_head = last.prev
        return new_head

    def print_list(self, head):
        curr = head
        print("null <->", end=" ")
        while curr:
            print(curr.data, end=" <-> ")
            curr = curr.next
        
        print('null')

arr = [4, 2, 3, 1]
list = Node(0)
head = list.arr_to_list(arr)
list.print_list(head)
list.reverse(head)
head1 = list.replace_reverse(head)
list.print_list(head1)
head2 = list.inplace_reversal(head)
list.print_list(head2)
print(head2.data)