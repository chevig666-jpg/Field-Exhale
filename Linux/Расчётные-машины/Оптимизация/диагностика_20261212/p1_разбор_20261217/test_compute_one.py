import sys, numpy as np
sys.path.insert(0, 'Linux/Расчётные-машины/Оптимизация')
import cmb11b as M
import cmb11b_cl as C
N=M.make_grid()
C.initialize_worker('stage1_planck', N, 10000, 'LSODA', 1.0/20001.0, True, 1e-6, None, False)
i,k,lm=0,0.009962794928651134,2708
out=C.compute_one((i,k,lm))
print('PH L2,3,10,100',out[3][0],out[3][1],out[3][8],out[3][98])
print('nfev',out[4],out[5])
