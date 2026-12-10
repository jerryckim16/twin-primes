"""Session 97 exploration helper: run Program 2's I-engine (indep/indep_In.py, written for arXiv:2109.02851v2) with
other parameters.  Usage (from code/twinupper/indep): python3 ../indep_In_params.py m rho rhop t1 t2 t3"""
import sys, re, os
sys.path.insert(0, os.getcwd())
m = sys.argv[1]; rho, rhop, t1, t2, t3 = sys.argv[2:7]
src = open("indep_In.py").read()
old = "rho, rhop, t1, t2, t3, eps = 0.27195, 0.12313, 0.16288, 0.20867, 0.24589, 0.002"
assert old in src
src = src.replace(old, f"rho, rhop, t1, t2, t3, eps = {rho}, {rhop}, {t1}, {t2}, {t3}, 0.002")
sys.argv = ["indep_In.py", m]
exec(compile(src, "indep_In.py(params)", "exec"), {"__name__": "__main__"})
