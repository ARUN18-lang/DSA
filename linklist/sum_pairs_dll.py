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
    
    def solve(self, head, target):
        temp1 = head
        ans = []
        while temp1:
            temp2 = temp1.next
            while temp2:
                #print(temp1.val, temp2.val)
                if temp2.val > target: break
                if temp1.val + temp2.val == target:
                    ans.append((temp1.val, temp2.val))
                temp2 = temp2.next
            temp1 = temp1.next
        return ans
            
    
l = Node()
l1 = l.arr_to_list([1, 2, 3, 4, 10])
l.print_list(l1)
print(l.solve(l1, 5))

