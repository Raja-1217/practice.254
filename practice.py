def even(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i, end=" ")

n = int(input("Enter the limit: "))
even(n)