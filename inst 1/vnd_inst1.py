import time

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
def profit(x):
    return sum(u[i] * x[i] for i in range(n))

def poids_total(x):
    return sum(w[i] * x[i] for i in range(n))

def solution_initiale_greedy():
    """Solution initiale via Greedy Max Density (u/w)"""
    indices = sorted(range(n), key=lambda i: u[i] / w[i], reverse=True)
    x = [0] * n
    p = 0
    for i in indices:
        if p + w[i] <= W:
            x[i] = 1
            p += w[i]
    return x

# ─── Structures de voisinage ──────────────────────────────────────────────────

def local_search_N1(x):
    """N1 : Flip-1 — ajouter ou retirer un seul objet (meilleure amélioration)"""
    x = x[:]
    amelioration = True
    while amelioration:
        amelioration = False
        best_gain = 0
        best_i = -1
        for i in range(n):
            xp = x[:]
            xp[i] = 1 - xp[i]
            if poids_total(xp) <= W:
                gain = profit(xp) - profit(x)
                if gain > best_gain:
                    best_gain = gain
                    best_i = i
        if best_i >= 0:
            x[best_i] = 1 - x[best_i]
            amelioration = True
    return x

def local_search_N2(x):
    """N2 : Swap — échanger un objet présent contre un objet absent"""
    x = x[:]
    amelioration = True
    while amelioration:
        amelioration = False
        best_gain = 0
        best_pair = (-1, -1)
        inside  = [i for i in range(n) if x[i] == 1]
        outside = [i for i in range(n) if x[i] == 0]
        for i in inside:
            for j in outside:
                xp = x[:]
                xp[i] = 0
                xp[j] = 1
                if poids_total(xp) <= W:
                    gain = profit(xp) - profit(x)
                    if gain > best_gain:
                        best_gain = gain
                        best_pair = (i, j)
        if best_pair[0] >= 0:
            x[best_pair[0]] = 0
            x[best_pair[1]] = 1
            amelioration = True
    return x

def local_search_N3(x):
    """N3 : Flip-2 — basculer deux objets simultanément"""
    x = x[:]
    amelioration = True
    while amelioration:
        amelioration = False
        best_gain = 0
        best_pair = (-1, -1)
        for i in range(n):
            for j in range(i + 1, n):
                xp = x[:]
                xp[i] = 1 - xp[i]
                xp[j] = 1 - xp[j]
                if poids_total(xp) <= W:
                    gain = profit(xp) - profit(x)
                    if gain > best_gain:
                        best_gain = gain
                        best_pair = (i, j)
        if best_pair[0] >= 0:
            x[best_pair[0]] = 1 - x[best_pair[0]]
            x[best_pair[1]] = 1 - x[best_pair[1]]
            amelioration = True
    return x

# ─── Algorithme VND ───────────────────────────────────────────────────────────
def vnd(x0):
    """Variable Neighborhood Descent — 3 voisinages"""
    x = x0[:]
    k = 1
    while k <= 3:
        if   k == 1: xp = local_search_N1(x)
        elif k == 2: xp = local_search_N2(x)
        else:        xp = local_search_N3(x)

        if profit(xp) > profit(x):
            x = xp
            k = 1       # Amélioration : repartir du 1er voisinage
        else:
            k += 1      # Pas d'amélioration : voisinage suivant
    return x

# ─── Exécution ────────────────────────────────────────────────────────────────
x0 = solution_initiale_greedy()
print(f"Solution initiale (Greedy Density) : profit = {profit(x0)}, poids = {poids_total(x0)}")

start    = time.time()
x_vnd    = vnd(x0)
cpu_time = time.time() - start

print("=" * 55)
print("  VND (Variable Neighborhood Descent) — Instance 1")
print("=" * 55)
print(f"  Profit total   : {profit(x_vnd)}")
print(f"  Poids total    : {poids_total(x_vnd)} / {W}")
print(f"  Objets choisis : {sum(x_vnd)} / {n}")
print(f"  Temps CPU      : {cpu_time:.6f} secondes")
print("=" * 55)
