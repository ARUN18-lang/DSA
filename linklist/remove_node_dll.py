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
    
    def solve(self, head):
        temp = head

        while temp and temp.next:
            next_node = temp.next
            if next_node.val == temp.val:
                delnode = next_node
                temp.next = next_node.next
                del delnode
            
            elif next_node.val != temp.val:
                temp.next = next_node
                next_node.prev = temp     
            
            temp = next_node
        return head
                
l = Node()
l1 = l.arr_to_list([1, 1, 1, 1, 2, 3, 3, 4, 4])
l.print_list(l1)
ans = l.solve(l1)
l.print_list(ans)

