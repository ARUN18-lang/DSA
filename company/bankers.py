def find_total_availability(allocation):
    r1, r2, r3 = 0, 0, 0
    for i, j, k in allocation:
        r1 += i
        r2 += j
        r3 += k
    
    return [os-r1, printer-r2, cpu-r3]

def calculate_remaining(allocation, max_need):
    processes = {i: list(allocation[i]) for i in range(no_of_process)}

    remaining = []
    for a, n in zip(allocation, max_need):
        temp = []
        for i in range(3):
            remain = abs(a[i]-n[i])
            temp.append(remain)
        remaining.append(temp)

    return remaining, processes
    
def bankers_algo(processes, remaining, availability):
    n = len(remaining)
    finished = [False]*n
    safe_sequence = []

    while len(safe_sequence) < n:
        allocated_in_this_round = False

        for r in range(n):
            if not finished[r]:
                if all(remaining[r][i] <= availability[i] for i in range(3)):

                    for i in range(3):
                        availability[i] += processes[r][i]
                    finished[r] = True
                    safe_sequence.append(r)
                    print('process executed, new availability: ', availability)
                    allocated_in_this_round = True
            
        if not allocated_in_this_round:
            print('deadlock possible')
            return 
                

    return safe_sequence

no_of_process = 5
os, printer, cpu = 10, 5, 7

allocation = [(0, 1, 0), (2, 0, 0), (3, 0, 2), (2, 1, 1), (0, 0, 2)]
max_need = [(7, 5, 3), (3, 2, 2), (9, 0, 2), (4, 2, 2), (5, 3, 3)]
total_availability = find_total_availability(allocation)
print("total_availability: ", total_availability)

remaining, processes = calculate_remaining(allocation, max_need)
print("remaining: ", remaining)
print("processes: ", processes)

safe_sequence = bankers_algo(processes, remaining, total_availability)
print('safe sequence: ', safe_sequence)