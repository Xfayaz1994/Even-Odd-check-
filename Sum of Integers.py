#calculate sum of integers from 1 to n

n = int(input("Tell me a number:- "))
sum = 0
for i in range(1, n + 1):
    sum = sum + i
print(f"The sum of integers from 1 to {n} is {sum}")