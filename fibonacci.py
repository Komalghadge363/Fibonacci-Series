def fibonacci_series(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
a = int(input("Enter Number of terms:"))
print("fibonacci series:")
fibonacci_series(a)