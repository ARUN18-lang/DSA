import heapq

def sort(bt):
    arr = []
    heapq.heapify(bt)
    for _ in range(len(bt)):
        mini = heapq.heappop(bt)
        arr.append(mini)
    return arr

def waiting_time(arr):
    time = 0
    wait_time = 0
    for t in arr:
        wait_time += time
        time += t
    
    return time, wait_time

bt = [4, 3, 7, 1, 2]
arr = sort(bt)
total_time, wait_time = waiting_time(arr)

print(f"total time : {total_time} \naverage waiting time : {wait_time/len(arr)}")