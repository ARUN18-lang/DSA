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
        
    def palindrome(self, head):
        slow = fast = head
        
        # finding middle of the list
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        second_half = self.reverse(slow.next)
        p1, p2 = head, second_half
        while p2:
            if p1.val != p2.val:
                self.reverse(second_half)
                return False
            p1 = p1.next
            p2 = p2.next
        
        self.reverse(second_half)
        return True
    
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
l1 = linklist.arr_to_list([1, 2, 3, 3, 2, 1])
l2 = linklist.arr_to_list([4, 5, 5, 2])
#linklist.print_list(l1)
ans = linklist.palindrome(l1)
print(ans)

