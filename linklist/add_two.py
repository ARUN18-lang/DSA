class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None
    
    def arr_to_list(self, arr):
        new_node = Node(arr[0])
        head = new_node
        for node in range(1, len(arr)):
            next_node = Node(arr[node])
            new_node.next = next_node
            new_node = new_node.next

        return head

    def print_list(self, lis):
        curr = lis
        while curr:
            print(curr.val, '->', end=" ")
            curr = curr.next
    
    def add_two_num(self, l1, l2):
        dummy = Node(0)
        curr = dummy
        carry = 0
        t1, t2 = l1, l2

        while t1 and t2:
            s = carry
            s += t1.val
            s += t2.val

            new_node = Node(s % 10)
            carry = s // 10
            curr.next = new_node
            curr = curr.next
            
            if t1: t1 = t1.next
            if t2: t2 = t2.next

        if carry:
            new_node = Node(carry)
            curr.next = new_node
        return dummy.next
            
linklist = Node()
l1 = linklist.arr_to_list([3, 4, 5, 4])
l2 = linklist.arr_to_list([4, 5, 5, 2])
#linklist.print_list(l1)
res = linklist.add_two_num(l1, l2)
linklist.print_list(res)
