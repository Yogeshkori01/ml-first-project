a = 5
b = 3

print("Arithmetic:")
print(a + b)
print(a - b)
print(a * b)
print(a / b)

print("\nLogical:")
print(a > 2 and b < 5)
print(a > 10 or b < 5)
print(not(a > b))

print("\nBitwise:")
print(a & b)
print(a | b)
print(a ^ b)

# comma type thing (python style)
x = (10, 20, 30)
print("\nLast value using tuple:", x[-1])

# size check
import sys
print("\nSize of a:", sys.getsizeof(a))