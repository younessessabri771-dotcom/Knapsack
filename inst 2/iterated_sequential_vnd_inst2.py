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

# ─── Iterated Sequential VND (Algorithme 10) ─────────────────────────────────
def iterated_sequential_vnd(x0, k_max=2):
    x = x0[:]
    improvement = True
    while improvement:
        improvement = False
        xp = vnd(x, k_max)
        if poids(xp) <= W and f(xp) > f(x):
            x = xp
            improvement = True
    return x

# ─── Exécution ────────────────────────────────────────────────────────────────
x0 = solution_initiale()
print(f"Instance 2 chargee : n={n}, W={W}")
print(f"Solution initiale  : profit = {f(x0)}, poids = {poids(x0)}")
print("Execution Iterated Sequential VND en cours (peut prendre du temps)...")

start = time.time()
x_ivnd = iterated_sequential_vnd(x0, k_max=2)
cpu_time = time.time() - start

print("=" * 57)
print("  Iterated Sequential VND — Instance 2")
print("=" * 57)
print(f"  Profit total   : {f(x_ivnd)}")
print(f"  Poids total    : {poids(x_ivnd)} / {W}")
print(f"  Objets choisis : {sum(x_ivnd)} / {n}")
print(f"  Temps CPU      : {cpu_time:.4f} secondes")
print("=" * 57)
