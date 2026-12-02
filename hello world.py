print("Hello World")
a = 10
b = 20

print("Before swapping:")
print("a =", a)
print("b =", b)

a, b = b, a

print("After swapping:")
print("a =", a)
print("b =", b)
a = 10
b = 10.5
c = "Hello"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))
num = int(input("Enter a decimal number: "))

binary = bin(num)

print("Binary number is:", binary[2:])
binary = input("Enter a binary number: ")

decimal = int(binary, 2)

hexa = hex(decimal)

print("Hexadecimal number is:", hexa[2:].upper())
a = 10
b = 4

print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)
