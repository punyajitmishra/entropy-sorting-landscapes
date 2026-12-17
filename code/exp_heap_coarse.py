"""Entropy path length of Heap Sort, recorded after each completed sift-down.
Run from inside code/."""
import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "numpy"], capture_output=True)
import numpy as np
from states import exact_log_omega, inversion_count

n = 100
S = exact_log_omega(n)
rng = np.random.default_rng(np.random.SeedSequence(entropy=20260927, spawn_key=(4, 1)))
lam = []
for _ in range(30):                      # same 30 inputs as exp_traj.py
    a = rng.permutation(n).tolist()
    m = [inversion_count(a)]

    def sift(size, i):
        while True:
            g = i
            for c in (2 * i + 1, 2 * i + 2):
                if c < size and a[c] > a[g]:
                    g = c
            if g == i:
                return
            a[i], a[g] = a[g], a[i]
            i = g

    for i in range(n // 2 - 1, -1, -1):
        sift(n, i)
        m.append(inversion_count(a))
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift(end, 0)
        m.append(inversion_count(a))
    assert a == sorted(a)
    s = S[m]
    lam.append(np.abs(np.diff(s)).sum() / s[0])
print(f"Heap Sort Lambda (per sift-down): {np.mean(lam):.3f}")
