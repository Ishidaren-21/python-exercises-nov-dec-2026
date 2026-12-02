def fibo(n):
    if n == 0:
        print(0)
        return
    if n == 1:
        print(1)
        return

    two_step = 0
    one_step = 1

    for _ in range(2, n + 1):
        current = one_step + two_step
        two_step = one_step
        one_step = current
        
    print(one_step)

fibo(35)
