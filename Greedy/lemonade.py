def solve(bills):
    fives = 0
    tens = 0
    twenties = 0

    for i in bills:
        if i == 5:
            fives += 1
        
        if i == 10:
            if fives <= 0: return False
            tens += 1
            fives -= 1

        if i == 20:
            if fives and tens:
                fives -= 1
                tens -= 1
                twenties += 1
            elif fives <= 3:
                return False
            else: fives -= 1
    return True
        
bills = [5, 5, 10, 10, 20]
print(solve(bills))