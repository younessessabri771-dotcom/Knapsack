import time
import random

# ─── Instance 1 ───────────────────────────────────────────────────────────────
n = 100
W = 1400
u = [4,7,8,2,1,1,9,5,5,3,9,9,5,4,4,9,3,7,9,7,10,9,1,9,5,3,2,6,2,2,
     3,10,4,2,4,5,9,2,5,8,5,2,9,6,1,8,10,6,1,8,6,4,8,8,8,1,8,9,9,3,
     5,6,3,7,6,8,8,3,4,3,10,4,6,4,2,2,6,10,10,8,3,7,7,10,8,7,1,1,4,8,
     5,6,3,9,8,7,6,5,5,1]
w = [18,16,18,11,13,17,10,19,14,17,19,12,17,10,20,16,15,16,10,20,11,20,
     14,16,19,13,16,19,16,12,17,11,16,17,12,12,19,13,18,14,14,16,11,10,
     10,19,12,13,20,20,19,12,12,18,17,20,15,16,18,10,15,19,12,16,12,15,
     11,12,20,20,15,18,15,13,19,15,15,11,18,11,15,18,10,18,19,12,16,17,
     16,17,12,12,14,15,15,15,12,16,16,12]

# ─── Fonctions utilitaires ────────────────────────────────────────────────────
def f(x):
    return sum(u[i] * x[i] for i in range(n))

def poids(x):
    return sum(w[i] * x[i] for i in range(n))

def solution_initiale():
    """Greedy Max Density comme solution de départ"""
    indices = sorted(range(n), key=lambda i: u[i] / w[i], reverse=True)
    x = [0] * n
    p = 0
    for i in indices:
        if p + w[i] <= W:
            x[i] = 1
            p += w[i]
    return x

# ─── 1-Flip Shaking (Algorithme 11) ───────────────────────────────────────────
# Perturbe la solution en effectuant r flips aléatoires (si réalisable)
def flip_shaking(x, r):
    xp = x[:]
    for _ in range(r):
        i = random.randint(0, n - 1)   # index aléatoire dans {1,...,n}
        xpp = xp[:]
        xpp[i] = 1 - xpp[i]           # 1-flip move
        if poids(xpp) <= W:            # accepter seulement si réalisable
            xp = xpp
    return xp

# ─── Exécution (démonstration avec r=5 flips) ────────────────────────────────
random.seed(42)
r = 5   # nombre de mouvements flip aléatoires

x0 = solution_initiale()
print(f"Solution initiale : profit = {f(x0)}, poids = {poids(x0)}")

start = time.time()
x_shaken = flip_shaking(x0, r)
cpu_time = time.time() - start

print("=" * 57)
print(f"  1-Flip Shaking (r={r} flips) — Instance 1")
print("=" * 57)
print(f"  Profit avant shaking : {f(x0)}")
print(f"  Profit apres shaking : {f(x_shaken)}")
print(f"  Poids total          : {poids(x_shaken)} / {W}")
print(f"  Objets choisis       : {sum(x_shaken)} / {n}")
print(f"  Temps CPU            : {cpu_time:.6f} secondes")
print("=" * 57)
