def ft_count_harvest_iterative(a = 0, i = 1):

    if a == 0:
        a = int(input("Days until harvest: "))
    
    if a < i:
        return

    print(f"Day {i}")

    if a == i:
        print(f"Harvest time!")
    
    ft_count_harvest_iterative(a, i + 1)

ft_count_harvest_iterative()