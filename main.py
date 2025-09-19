# Program to simulate the circuit output Q

def circuit_output(A, B, C):
    Q = (A & B) | ((B | C) & (A & C))
    return Q

# Test all possible inputs of A, B, C (0 or 1)
print("A B C | Q")
for A in [0, 1]:
    for B in [0, 1]:
        for C in [0, 1]:
            print(A, B, C, " | ", circuit_output(A, B, C))
