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
    
    def remove_node(self, arr, n):
        cnt = 0
        temp = arr

        while temp:
            cnt += 1
            temp = temp.next
        
        if cnt == n:
            delnode = arr.next
            arr = delnode
            del delnode
        else:
            res = cnt - n
            temp = arr
            while temp:
                res -= 1
                if res == 0: break
                temp = temp.next
            delnode = temp.next
            temp.next = temp.next.next
            del delnode
        return arr

    def method2(self, head, n):
        if head is None:
            return None
        
        fast = head
        for _ in range(n):
            fast = fast.next
        slow = head

        while fast.next is not None:
            slow = slow.next
            fast = fast.next
        
        delnode = slow.next
        slow.next = slow.next.next
        del delnode

        return head


     
linklist = Node()
l1 = linklist.arr_to_list([3, 4, 5, 4, 7])
l2 = linklist.arr_to_list([4, 5, 5, 2])
#linklist.print_list(l1)
res = linklist.remove_node(l1, 3)
linklist.print_list(res)
ans = linklist.method2(l2, 3)
linklist.print_list(ans)

