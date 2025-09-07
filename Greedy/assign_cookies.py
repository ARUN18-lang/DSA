def solve(children , cookies):
    l, r = 0, 0

    no_of_children_satisfied = 0
    children = sorted(children)
    cookies = sorted(cookies)
    print(children, cookies)

    while l < len(children) and r < len(cookies):
        if children[l] <= cookies[r]:
            l += 1 
            r += 1
            no_of_children_satisfied += 1

        else:
            r += 1
    
    return no_of_children_satisfied

children = [1, 5, 3, 3, 4]
cookies = [4, 2, 1, 2, 1, 3]
print(solve(children, cookies))