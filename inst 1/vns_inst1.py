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

random.seed(42)

# ─── Fonctions utilitaires ────────────────────────────────────────────────────
def f(x):
    return sum(u[i] * x[i] for i in range(n))

def poids(x):
    return sum(w[i] * x[i] for i in range(n))

def solution_initiale():
    indices = sorted(range(n), key=lambda i: u[i] / w[i], reverse=True)
    x = [0] * n
    p = 0
    for i in indices:
        if p + w[i] <= W:
            x[i] = 1
            p += w[i]
    return x

# ─── N1 : Flip-1 Local Search ─────────────────────────────────────────────────
def flip1_local_search(x):
    x = x[:]
    improvement = True
    while improvement:
        improvement = False
        best_gain, best_i = 0, -1
        for i in range(n):
            xp = x[:]
            xp[i] = 1 - xp[i]
            gain = f(xp) - f(x)
            if poids(xp) <= W and gain > best_gain:
                best_gain, best_i = gain, i
        if best_i >= 0:
            x[best_i] = 1 - x[best_i]
            improvement = True
    return x

# ─── N2 : Swap Local Search (First-Improvement) ───────────────────────────────
def swap_local_search(x):
    x = x[:]
    improvement = True
    while improvement:
        improvement = False
        for i in range(n - 1):
            for j in range(i + 1, n):
                if x[i] != x[j]:
                    xp = x[:]
                    xp[i], xp[j] = xp[j], xp[i]
                    if poids(xp) <= W and f(xp) > f(x):
                        x = xp
                        improvement = True
                        break
            if improvement:
                break
    return x

# ─── VND (Algorithme 9) ───────────────────────────────────────────────────────
def vnd(x, k_max=2):
    x = x[:]
    k = 1
    while k <= k_max:
        xp = flip1_local_search(x) if k == 1 else swap_local_search(x)
        if poids(xp) <= W and f(xp) > f(x):
            x, k = xp, 1
        else:
            k += 1
    return x

# ─── 1-Flip Shaking (Algorithme 11) ───────────────────────────────────────────
def flip_shaking(x, r):
    xp = x[:]
    for _ in range(r):
        i = random.randint(0, n - 1)
        xpp = xp[:]
        xpp[i] = 1 - xpp[i]
        if poids(xpp) <= W:
            xp = xpp
    return xp

# ─── VNS (Algorithme 14) ──────────────────────────────────────────────────────
# Stopping criterion : temps limite t_max (en secondes)
# Shaking : 1-Flip avec r flips (r augmente avec k)
# Local search : VND (intensification)
def vns(x0, k_max=3, t_max=100):
    x     = x0[:]
    x_star = x0[:]
    t_debut = time.time()
    iterations = 0

    while (time.time() - t_debut) < t_max:
        k = 1
        while k <= k_max:
            # Shaking : perturber avec k flips aléatoires
            xp  = flip_shaking(x, r=k)
            # Local Search : VND pour intensifier
            xpp = vnd(xp)

            if poids(xpp) <= W and f(xpp) > f(x):
                x = xpp
                if f(x) > f(x_star):
                    x_star = x[:]
                k = 1               # amélioration : repartir du 1er voisinage
            else:
                k += 1              # pas d'amélioration : voisinage suivant
        iterations += 1

    return x_star, iterations

# ─── Exécution ────────────────────────────────────────────────────────────────
x0 = solution_initiale()
print(f"Solution initiale (Greedy Density) : profit = {f(x0)}, poids = {poids(x0)}")

t_max = 10   # 10 secondes pour la démonstration (mettre 100 pour le rapport)
print(f"Execution VNS (t_max={t_max}s) en cours...")

start = time.time()
x_vns, iters = vns(x0, k_max=3, t_max=t_max)
cpu_time = time.time() - start

print("=" * 57)
print("  VNS (Variable Neighborhood Search) — Instance 1")
print("=" * 57)
print(f"  Profit total   : {f(x_vns)}")
print(f"  Poids total    : {poids(x_vns)} / {W}")
print(f"  Objets choisis : {sum(x_vns)} / {n}")
print(f"  Iterations VNS : {iters}")
print(f"  Temps CPU      : {cpu_time:.4f} secondes")
print("=" * 57)
