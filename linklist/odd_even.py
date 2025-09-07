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
    
    def odd_even(self, arr):
        ds = []
        temp = arr
        
        #odd
        while temp and temp.next is not None:
            ds.append(temp.val)
            temp = temp.next.next
        if temp: ds.append(temp.val)
        #even
        temp1 = arr.next
        while temp1 and temp1.next is not None:
            ds.append(temp1.val)
            temp1 = temp1.next.next
        if temp1: ds.append(temp1.val)

        # link list replacing 
        ind = 0
        temp = arr
        while temp:
            temp.val = ds[ind]
            ind += 1
            temp = temp.next
        
        return arr
    
   
            
linklist = Node()
l1 = linklist.arr_to_list([3, 4, 5, 4])
l2 = linklist.arr_to_list([4, 5, 5, 2])
#linklist.print_list(l1)
ans = linklist.odd_even(l1)
linklist.print_list(ans)
