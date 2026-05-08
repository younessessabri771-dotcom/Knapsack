import time, re

# ─── Chargement Instance 2 depuis data_knapsack.txt ──────────────────────────
with open('data_knapsack.txt', 'r') as f:
    content = f.read()
block = content.split('n=')[2]
W     = int(re.search(r'W=(\d+);', block).group(1))
u     = [int(x) for x in re.search(r'u=\[(.*?)\];', block, re.DOTALL).group(1).split()]
w     = [int(x) for x in re.search(r'w=\[(.*?)\];', block, re.DOTALL).group(1).split()]
n     = len(u)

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

# ─── Swap Local Search — First Improvement (Algorithme 6) ────────────────────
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

# ─── Exécution ────────────────────────────────────────────────────────────────
x0 = solution_initiale()
print(f"Instance 2 chargee : n={n}, W={W}")
print(f"Solution initiale  : profit = {f(x0)}, poids = {poids(x0)}")

start = time.time()
x_swap = swap_local_search(x0)
cpu_time = time.time() - start

print("=" * 57)
print("  Swap Local Search (First-Improvement) — Instance 2")
print("=" * 57)
print(f"  Profit total   : {f(x_swap)}")
print(f"  Poids total    : {poids(x_swap)} / {W}")
print(f"  Objets choisis : {sum(x_swap)} / {n}")
print(f"  Temps CPU      : {cpu_time:.6f} secondes")
print("=" * 57)
