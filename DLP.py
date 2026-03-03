from Crypto.Util.number import inverse
from math import isqrt
import time

def additionPoints(p: tuple, q: tuple, a: int, b: int, prime: int) -> tuple:
    if p == (0,1,0):
        return q
    elif q == (0,1,0):
        return p
    
    op = q[0]-p[0]
    if op != 0:
        inv = inverse(op, prime)    
        lam = (((q[1]-p[1])%prime) * inv)%prime
        x3 = (pow(lam, 2, prime) - q[0] - p[0]) % prime
        y3 = (lam*(p[0]-x3)-p[1]) % prime
        return (x3, y3, 1)
    else:
        return (0, 1, 0)

def doublingPoint(p: tuple, a: int, b: int, prime: int) -> tuple:
    if p==(0,1,0):
        return p
    
    op = 2*p[1]
    if op != 0:
        inv = inverse(op, prime)
        lam = ((3*pow(p[0], 2) + a) * inv) % prime
        x3 = (pow(lam, 2, prime) - p[0] - p[0]) % prime
        y3 = (lam*(p[0]-x3)-p[1]) % prime
        return (x3, y3, 1)
    else:
        return (0, 1, 0)

def kP(a: int, b: int, p: int, point: tuple, k:int) -> tuple:
    if p==(0,1,0):
        return (0,1,0)

    kp = doublingPoint(point, a, b, p)
    i=2
    while i != k:
        kp = additionPoints(kp, point, a, b, p)
        i += 1
    return kp

def dlpInEc(a: int, b: int, p: int, point: tuple, generator: tuple) -> int:
    hasse_theorem = p + 1 + 2*int(isqrt(p))
    result = doublingPoint(generator, a, b, p)
    for i in range(2, hasse_theorem+1):
        if result == point:
            return i
        result = additionPoints(result, generator, a, b, p)
    return None

if __name__ == "__main__":
    while 1:
        print("\n\t\t----- DLP in EC -----")
        print("1) kP\n2) DLP in elliptic curves\n3) Exit")
        option = int(input("\nSelect an option: "))
        
        match option:
            case 1:
                a, b, p = map(int, input("\nWrite an elliptitc curve -> a b p: ").split())
                point = tuple(map(int, input("Write a point -> x1 y1 z1: ").split()))
                k = int(input("Write k to do kP: "))
                kp = kP(a, b, p, point, k)
                print(f"\n{k}{point} = {kp}")
            
            case 2:
                a, b, p = map(int, input("\nWrite an elliptic curve -> a b p: ").split())
                point = tuple(map(int, input("Write a point (P) -> x1 y1 z1: ").split()))
                generator = tuple(map(int, input("Write a generator point (G) -> x2 y2 z2: ").split()))
                start_time = time.time()
                k = dlpInEc(a, b, p, point, generator)
                end_time = time.time()
                total_time = end_time - start_time
                if k:
                    print(f"\n{point} = k{generator} where k = {k}\nTime: {total_time:.10f} seconds")
                else:
                    print(f"\nNo result found :(\nTime: {total_time:.10f} seconds")
                    
            case 3:
                exit(0)