import time, re, random

# ─── Chargement Instance 2 depuis data_knapsack.txt ──────────────────────────
with open('data_knapsack.txt', 'r') as f:
    content = f.read()
block = content.split('n=')[2]
W     = int(re.search(r'W=(\d+);', block).group(1))
u     = [int(x) for x in re.search(r'u=\[(.*?)\];', block, re.DOTALL).group(1).split()]
w     = [int(x) for x in re.search(r'w=\[(.*?)\];', block, re.DOTALL).group(1).split()]
n     = len(u)
random.seed(42)

# ─── Fonctions utilitaires ────────────────────────────────────────────────────
def f(x):      return sum(u[i] * x[i] for i in range(n))
def poids(x):  return sum(w[i] * x[i] for i in range(n))

def solution_initiale():
    indices = sorted(range(n), key=lambda i: u[i] / w[i], reverse=True)
    x, p = [0] * n, 0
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

# ─── N2 : Swap Local Search — First Improvement ───────────────────────────────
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
        i   = random.randint(0, n - 1)
        xpp = xp[:]
        xpp[i] = 1 - xpp[i]
        if poids(xpp) <= W:
            xp = xpp
    return xp

# ─── VNS (Algorithme 14) ──────────────────────────────────────────────────────
def vns(x0, k_max=3, t_max=100):
    x      = x0[:]
    x_star = x0[:]
    t0     = time.time()
    iters  = 0

    while (time.time() - t0) < t_max:
        k = 1
        while k <= k_max:
            xp  = flip_shaking(x, r=k)   # Perturbation
            xpp = vnd(xp)                 # Recherche locale (VND)

            if poids(xpp) <= W and f(xpp) > f(x):
                x = xpp
                if f(x) > f(x_star):
                    x_star = x[:]
                k = 1
            else:
                k += 1
        iters += 1

    return x_star, iters

# ─── Exécution ────────────────────────────────────────────────────────────────
x0 = solution_initiale()
print(f"Instance 2 chargee : n={n}, W={W}")
print(f"Solution initiale  : profit = {f(x0)}, poids = {poids(x0)}")

t_max = 100  # 100 secondes (critere d'arret du rapport)
print(f"Execution VNS (t_max={t_max}s) en cours...")

start = time.time()
x_vns, iters = vns(x0, k_max=3, t_max=t_max)
cpu_time = time.time() - start

print("=" * 57)
print("  VNS (Variable Neighborhood Search) — Instance 2")
print("=" * 57)
print(f"  Profit total   : {f(x_vns)}")
print(f"  Poids total    : {poids(x_vns)} / {W}")
print(f"  Objets choisis : {sum(x_vns)} / {n}")
print(f"  Iterations VNS : {iters}")
print(f"  Temps CPU      : {cpu_time:.4f} secondes")
print("=" * 57)
