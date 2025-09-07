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
    
    def length_of_loop(self, head):
        temp = head
        d = {}
        
        
            
linklist = Node()
l1 = linklist.arr_to_list([3, 1])
l2 = linklist.arr_to_list([9, 8])


