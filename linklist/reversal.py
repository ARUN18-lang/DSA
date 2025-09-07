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


    def reverse(self, head):
        if head is None or head.next is None:
            return head
        
        temp = head
        ds = []
        while temp:
            ds.append(temp.val)
            temp = temp.next
        
        ds = ds[::-1]
        ind = 0
        temp = head
        while temp:
            temp.val = ds[ind]
            ind += 1
            temp = temp.next
        return head

    def inplace_reversal(self, head):
        if head is None or head.next is None: return head

        temp = head
        prev = None

        while temp:
            next = temp.next
            temp.next = prev
            prev = temp
            temp = next
        return prev
    

linklist = Node()
l1 = linklist.arr_to_list([3, 4, 5, 4])
l2 = linklist.arr_to_list([4, 5, 5, 2])
#linklist.print_list(l1)
ans = linklist.reverse(l1)
linklist.print_list(ans)
ans1 = linklist.inplace_reversal(l2)
linklist.print_list(ans1)
