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
        print('None')

    def solve(self, head):
        dummy = Node(0)
        curr = dummy
        carry = 1

        reverse = self.reverse(head)
        temp = reverse

        while temp:
            s = carry
            if temp:
                s += temp.val
                temp = temp.next

            new_node = Node(s % 10)
            carry = s // 10
            curr.next = new_node
            curr = curr.next

        if carry:
            new_node = Node(carry)
            curr.next = new_node

        newHead = dummy.next
        reverse2 = self.reverse(newHead)
        return reverse2
    
    def reverse(self, head):
        prev = None
        temp = head

        while temp:
            next = temp.next
            temp.next = prev
            prev = temp
            temp = next
        return prev
            
linklist = Node()
l1 = linklist.arr_to_list([3, 4, 5, 9])
l2 = linklist.arr_to_list([4, 5, 5, 2])
#linklist.print_list(l1)
ans = linklist.solve(l1)
linklist.print_list(ans)
