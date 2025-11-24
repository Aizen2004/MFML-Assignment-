import math

def dot(u, v):
    return sum(u[i] * v[i] for i in range(len(u)))

def subtract(u, v):
    return [u[i] - v[i] for i in range(len(u))]

def scalar_multiply(c, u):
    return [c * i for i in u]

def norm(u):
    return math.sqrt(dot(u, u))

def gram_schmidt(A):
    Q = []
    for a in A:
        u = a[:]
        for q in Q:
            proj = scalar_multiply(dot(a, q), q)
            u = subtract(u, proj)
        u_norm = norm(u)
        q = scalar_multiply(1 / u_norm, u)
        Q.append(q)
    return Q

A = [
    [1, 1, 0],
    [1, 0, 1],
    [1, 1, 1]
]

A = list(map(list, zip(*A)))
Q = gram_schmidt(A)

print("Orthonormal column vectors (Q):")
for col in Q:
    print(col)
