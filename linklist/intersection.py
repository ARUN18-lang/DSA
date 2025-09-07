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
    
    def intersect(self, head1, head2):
        n1, n2 = 0, 0
        temp1, temp2 = head1, head2
        while temp1:
            n1 += 1
            temp1 = temp1.next
        
        while temp2:
            n2 += 1
            temp2 = temp2.next

        t1 = head1
        t2 = head2

        if n1 < n2:
            t1 = head1
            for _ in range(abs(n1-n2)):
                t2 = t2.next
            
        else:
            t2 = head2
            for _ in range(abs(n1-n2)):
                t1 = t1.next
        
        while t1 or t2:
            if t1 == t2:
                return t1.val
            t1 = t1.next
            t2 = t2.next
        return None
            
linklist = Node()
l1 = linklist.arr_to_list([3, 1])
l2 = linklist.arr_to_list([9, 8])
common = linklist.arr_to_list([4, 6, 2])

tail1 = l1
while tail1.next:
    tail1 = tail1.next
tail1.next = common

tail2 = l2
while tail2.next:
    tail2 = tail2.next
tail2.next = common

linklist.print_list(l1)
linklist.print_list(l2)

print(linklist.intersect(l1, l2))

