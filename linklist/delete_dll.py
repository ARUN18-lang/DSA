class Node:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None

    def arr_to_list(self, arr):
        temp = Node(arr[0])
        head = temp

        for node in range(1, len(arr)):
            new_node = Node(arr[node])
            temp.next = new_node
            new_node.prev = temp
            temp = temp.next
        return head
    
    def print_list(self, arr):
        temp = arr

        while temp:
            print(temp.val, '<->', end=" ")
            temp = temp.next
        print('None')
    
    def delete(self, head, key):
        temp = head
        prev = None

        while temp:
            next = temp.next
            if temp.val == key:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    head = temp.next
                if temp.next:
                    temp.next.prev = temp.prev
            temp = next
        
        return head
    
l = Node()
l1 = l.arr_to_list([10, 2, 3, 10, 10])
l.print_list(l1)
ans = l.delete(l1, 10)
l.print_list(ans)

