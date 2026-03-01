# kP and DLP in EC

The curve has the form:

    y² = x³ + ax + b

Points are represented as:

- Affine point: (x, y, z) with z = 1  
- Point at infinity: (0, 1, 0)

---

### 1. Scalar Multiplication (kP)

Computes:

    Q = kP

Where:

- P is a point on the curve
- k is an integer where k>=2

The program performs scalar multiplication using **repeated point addition**:

    kP = P + P + P + ... (k times)

### 2. Solve ECDLP (Brute Force)

Solves the Elliptic Curve Discrete Logarithm Problem:

Given:

    P and Q

Find:

    k such that Q = kP where k>=2

The program solves it using brute force by computing:

    P, 2P, 3P, 4P, ...

Until:

    kP = Q