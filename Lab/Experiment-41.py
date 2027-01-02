# Experiment 41: Demonstrate Homomorphic Addition Concept

import math, random

random.seed(3)
p, q = 104729, 1299709                  # toy primes (real keys use 1024+ bit primes)
n = p * q
n2 = n * n
lam = math.lcm(p - 1, q - 1)
mu = pow(lam, -1, n)

def encrypt(m):
    while True:
        r = random.randrange(2, n)
        if math.gcd(r, n) == 1:
            break
    return (1 + m * n) * pow(r, n, n2) % n2

def decrypt(c):
    return (pow(c, lam, n2) - 1) // n * mu % n

m1, m2 = 1500, 2700
c1, c2 = encrypt(m1), encrypt(m2)
print("Enc(1500) =", c1)
print("Enc(2700) =", c2)
c_sum = c1 * c2 % n2                    # homomorphic addition
print("Decrypt(c1 * c2)  =", decrypt(c_sum), " (expected", m1 + m2, ")")
c_scaled = pow(c1, 4, n2)               # homomorphic multiplication by a constant
print("Decrypt(c1 ^ 4)   =", decrypt(c_scaled), " (expected", m1 * 4, ")")