import numpy as np

def ising_ground_energy(n: int, j: float = 1.0, h: float = 0.5) -> float:
    dim = 2**n
    H = np.zeros((dim, dim), dtype=float)
    for s in range(dim):
        bits = [(s >> k) & 1 for k in range(n)]
        for k in range(n - 1):
            if bits[k] == bits[k + 1]:
                H[s, s] -= j
            else:
                H[s, s] += j
        for k in range(n):
            if bits[k] == 0:
                t = s ^ (1 << k)
                H[s, t] -= h
    vals = np.linalg.eigvalsh(H)
    return float(vals.min())
