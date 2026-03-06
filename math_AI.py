#LINEAR ALGEBRA
#vector addition
import numpy as np
"""
def vec_add(a,b):
    vec_add = np.add(a,b)
    return vec_add

a= [1,2,3]
b= [4,5,6]
vec_add = vec_add(a,b)
print(vec_add)

def vec_add(a,b,c):
    vec_add = np.add(np.add(a,b),c)
    return vec_add

a= [1,2,3,0]
b= [0,1,2,4]
c= [2,6,18,6.5]
vec_add = vec_add(a,b,c)
print(vec_add)

def scalar_add(m):
    v = np.array([1,-1,2])
    sc_add = v * m
    return sc_add
sc_add = scalar_add(int(input('m> ')))
print (sc_add)

def dot_pr(u,w):
    AB = np.dot(u,w)
    return AB
u = [2,3,6,8,2,3,6,8]
w = [4,-1,-5,-11,4,-1,-5,-11]
AB = dot_pr(u,w)
print(AB)

def v_norm():
    x = np.array([1,1,np.sqrt(2)])
    nm = np.linalg.norm(x)
    return nm
nm = v_norm()
print(nm)

def cross_v():
    a = [1,2,3]
    b = [4,5,6]
    cross_pr = np.cross(a,b)
    return cross_pr
cross_pr = cross_v()
print(cross_pr)

"""

#MATRICES
"""
def Tmat():
    A = np.array([[1,2],[3,4]])
    tMat = A.T
    return tMat
tMat = Tmat()
print (tMat)

def dotP():
    B = ([[1,0],[0,1]])
    C = ([[5,6],[7,8]])
    BdotC = np.dot(B,C)
    return BdotC
BdotC = dotP()
print(BdotC)

def EWM():
    EWM = D * E
    return EWM
D = np.array([1,2])
E = np.array([3,4])
EWM = EWM()
print(EWM)

def linEq():
    A = np.array([[2,1],[4,3]])
    b = np.array([5,11])
    linEq = np.linalg.solve(A,b)
    return linEq
linEq = linEq()
print(linEq)

def detM():
    M = np.array([[1,2,3],[4,5,6],[7,8,9]])
    detM = np.linalg.det(M)
    return detM
detM = detM()
print(round(detM))

def InvM():
    N = np.array([[4,7],[2,6]])
    InvM = np.linalg.inv(N)
    return InvM
InvM = InvM()
print(InvM)

def eigV():
    V = np.array([[2,1],[1,2]])
    eigV = np.linalg.eigvals(V)
    return eigV
eigV = eigV()
print(eigV)

def trM():
    Q = np.array([[1,2,3],[0,4,5],[6,7,8]])
    trM = np.trace(Q)
    return trM
trM = trM()
print(trM)

def crsP():
    r = np.array([1,0,0])
    s = np.array([0,1,0])
    crsP = np.cross(r,s)
    return crsP
crsP = crsP()
printcrsP)

def Opr():
    m = np.array([[1,2,3],[4,5,6]])
    n = np.array([8,3])
    Opr = np.outer(m,n)
    return Opr
Opr = Opr()
print(Opr)

def diaM():
    v = np.array([10,20,30])
    diaM = np.diag(v)
    return diaM
diaM = diaM()
print(diaM)


#limits using numpy and sympy

#numpy 
#M1 = gradient 

def limiteq1():
    dx_dy = np.gradient(x, y)
    return dx_dy
x = np.linspace(-2, 2, 30)
y = x**2
dx_dy = limiteq1()
print(dx_dy)

#M2 = diff 

def limiteq2():
    dx = np.diff(x)
    dy = np.diff(y)
    dx_dy = dy/dx
    return dx_dy
x = np.linspace(-3,3,24)
y = x**2
dx_dy = limiteq2()
print(dx_dy)
"""
import sympy as sp
"""
#using sympy 
#M1 
import sympy as sp
def limiteq(f):
    x, h = sp.symbols('x h')
    expr = (f.subs(x, x+h) - f) / h
    lim = sp.limit(expr, h, y)
    return expr, lim
f = sp.sympify(input('f(x): '))
y = sp.sympify(input('h>: '))
expr , lim = limiteq(f)
print(f'sol:{lim}')

#Derivative
#Derivative of f(x)=3x2+2x−1f(x)=3x2+2x−1; sol: f′(x)=6x+2
def der():
    f = np.poly2d([3, 2, -1])
    f_prime = f.deriv()
    return f, f_prime
f, f_prime = der()
print (f'{f}, \n, \n{f_prime}')

#for sympy 
def deriv():
    x = sp.symbols('x')
    fd = sp.deriv(f, x)
    return f, fd
f = input('f(x): ')
f , fd = deriv()
print (f'f(x)={f} , \nfd = {fd}')

#chain rule
def deriv():
    x,y = sp.symbols('x y')
    fd = sp.deriv(f, x)
    return f, fd
f = input('f(x): ')
f , fd = deriv()
print (f'f(x)={f} , \nfd = {fd}')

#Compute the gradient of g(x,y)=x2+y2
#from sympy import symbols, diff 
def grad():
    x, y = sp.symbols('x y')
    g = x**2 + y**2
    grad = [sp.diff(g, x), sp.diff(g , y)]
    return g, grad
g, grad = grad()
print(g, grad)

#Product rule: deriv xe^x
def prodR():
    x = sp.symbols('x')
    #p = x*sp.exp(x)
    prod = sp.diff(p, x)
    return p, prod
p = input('f(x): ')
p, prod = prodR()

print (f'p: {p}, \n,\nProdR:{prod}')


#derivatives in numpy
import numpy as np
import matplotlib.pyplot as plt

#Q1: 3x^2+2x+1
def f(x):
    x = np.linspace(2,-2,100)
    y = f(x)
    return 
"""
import matplotlib.pyplot as plt
"""
class derivative:
    
    def f(x,a,b,c):
        fx = a*x**2 + b*x + c
        return fx
    x = np.linspace(2,  -2, 100)
    a = int(input('x^2: '))
    b = int(input('x: '))
    c = int(input('c: '))
    fx = f(x,a,b,c)
    dy_dx = np.gradient(fx, x)
    print(fx, dy_dx)
    #print (y)
    plt.subplot(1,2,1)
    plt.plot( x, fx, label="f(x)", color='red')
    plt.plot( x, dy_dx, label="f'(x)", color='green')
    plt.grid()
    plt.xlabel('X_values')
    plt.ylabel('fx_vals')
    plt.legend()
    plt.show()

#Partial ∂/∂x(x2y+3xy)
class partialEq:
    def f(x,y):
        fa = x**2*y + 3*x*y
        return fa
    x = np.linspace (2,-2,10)
    y = np.linspace (2,-2,10)
    X, Y = np.meshgrid(x,y)
    Z = f(X, Y)
    print(Z)
    contour = plt.contour(X, Y, Z, levels=80)
    plt.clabel(contour, inline=True, fontsize=9)
    plt.grid()
    #plt.legend()
    plt.show()
    
# chain rule (x**2+1)**3
class chainEq:
    def f(x):
        fc = (x**2+1)**3
        return fc
    x= np.linspace(10, -0.5, 100)
    fc = f(x)
    dy_dx = np.gradient(fc, x)
    print(fc)
    print(f'\ndy_dx:\n{dy_dx}')
    plt.plot(x,fc, label='chain')
    plt.xlabel('x_vals')
    plt.ylabel("f'x")
    plt.legend()
    plt.grid()
    plt.show()


#gradient g[x,y]= x**2 + y**2

class gradEq:
    def g(x,y):
        gxy = x**2 + y**2
        return gxy
    x = np.linspace (10,-10,20)
    y = np.linspace (10,-10,20)
    X, Y = np.meshgrid(x, y)
    Z = g(X, Y)
    grad_x = np.gradient(Z, x, axis=1)
    grad_y = np.gradient(Z, y, axis=0)
    print(Z, grad_x, grad_y)
    
    plt.plot(Z, grad_x, label="Z vs g'x", color='red')
    plt.plot(Z, grad_y, label="Z vs g'y", color='green')
    plt.xlabel('grad_x')
    plt.ylabel('grad_y')
    #plt.legend()
    plt.grid()
    plt.show()
        
  
    contour = plt.contour(Z, grad_x, grad_y, label="Z vs g'(x,y)")
    plt.clabel(contour, inline= True)
    plt.xlabel('x')
    plt.ylabel('y')
    #plt.legend()
    plt.grid()
    plt.show()

    contour = plt.quiver(X,Y, grad_x, grad_y, label="Z vs g'(x,y)")
    plt.xlabel('x')
    plt.ylabel('y')
    #plt.legend()
    plt.grid()
    plt.show()

#product rule
import sympy as sp
class productEq:    
    def p():
        x = sp.symbols('x')
        q = (input('q: '))
        p = sp.simplify(q)
        px = sp.diff(p,x)
        print (f"(p:{p},\np'x: {px})")
        return p, px

p, px = productEq.p()
x1 = np.linspace(0,10,10)
def pr(x1):
    pr = np.array([float(px.subs('x', xi))for xi in x1])
    return pr

pr = pr(x1)
dy_pr_dx = np.gradient(pr, x1)
print (x1, pr, dy_pr_dx)
#    plt.plot(pr, dy_pr_dx)
plt.plot(x1, dy_pr_dx, color='red')
plt.scatter(x1, pr)
plt.grid()
plt.show()


#Integral: ∫(2x+3) dx
import sympy as sp
import pandas as pd

class integral:
     def S():
        x,y = sp.symbols('x y')
        qa = input('qa: ')
        Sa = sp.simplify(qa)
        Sr1 = sp.integrate(Sa, x)
        Sr2 = sp.integrate(Sa, y)
        print(f"S(x):{Sr1}, S(y):{Sr2}")
        return qa, Sa, Sr1, Sr2

qa, Sa, Sr1, Sr2 = integral.S()
x1 = np.linspace(0, 1, 10)
y1 = np.linspace(2.5,-2.5,25)
def S(x1, y1, y_val=0):
    Sb = np.array([float(Sr1.subs({'x':xi, 'y':y_val})) for xi in x1])
    Sc = np.array([float(Sr2.subs({'x':0, 'y':yi})) for yi in y1])
    return Sb, Sc
Sb, Sc = S(x1, y1, y_val=1)
X , Y = np.meshgrid(x1, y1)
Z = np.array([[float(Sa.subs({'x':xi, 'y':yi}))for xi in x1]for yi in y1])
#header_df = pd.DataFrame([['User input: '+ str(Sa)]])
df = pd.DataFrame({
    'date': pd.Timestamp.now(),
    'x_val': X.flatten(),
    'y_val': Y.flatten(),
    "F'x_y": Z.flatten()
})
#df = pd.concat([header_df, data_df], ignore_index=True)
with pd.ExcelWriter(qa+'.xlsx', engine='openpyxl')as writer:
    pd.DataFrame([[f'User input: {qa}']]).to_excel(
        writer, sheet_name = 'Sheet1', index=False, header=False, startrow=0
    )
    pd.DataFrame([[f"F'x: {Sr1}"]]).to_excel(
        writer, sheet_name = 'Sheet1', index=False, header=False, startrow=1
    )
    pd.DataFrame([[f"F'y: {Sr2}"]]).to_excel(
        writer, sheet_name = 'Sheet1', index=False, header=False, startrow=2
    )
    df.to_excel(writer, sheet_name='Sheet1',index=False, startrow=4)
print(df.head(1))
#inte_x1 = np.trapezoid(Sb, x1, y1)
#print(Sb, Sc)
plt.plot(x1, Sb)
plt.plot(y1, Sc)
plt.grid()
plt.show()

contour = plt.contour(X,Y,Z, levels=10)
plt.clabel(contour, inline=True)
plt.grid()
plt. show()

#derivative f(x) = 1/1+exp(-x)
##f(x) = f(x)*(1-f(x))

import sympy as sp
class derivative:
    def f():
        x = sp.symbols('x')
        da = input('da: ')
        y = sp.sympify(da) 
        fy = sp.diff(y,x).doit()
        t = ( (1-y) *y )
        print(f'{fy}, \n{t}')
        return t, y, fy
#b = derivative()
t, y, fy = derivative.f()
def f1():
    if sp.simplify(fy-t) == 0:
        print ("hence proved : f(y) == y*(1-y)")
    else:
        print("check again")
f1()

#Second deriv h(x)=x3
import sympy as sp
class derivative:
    def f():
        x = sp.symbols('x')
        da = input('da: ')
        y = sp.sympify(da) 
        fy = sp.diff(y,x).doit()
        f1y = sp.diff(fy,x).doit()
        print(f'{fy}, \n{f1y}')
        return y, fy, f1y
#b = derivative()
y, fy, f1y = derivative.f()
x1 = np.linspace(5, -5, 30)

def f_y():
    fx1 = np.array([float(fy.subs('x',xi)) for xi in x1])
    fx2 = np.array([float(f1y.subs('x',xi)) for xi in x1])
    return fx1, fx2

fx1, fx2 = f_y()
print(fx1, fx2)
plt.plot(fx1, x1, color='blue')
plt.plot(fx2, x1, color='green')
plt.grid()
plt.show()

#jacobian

import sympy as sp
import numpy as np

class jacobian:
    def j():
        x,y,z = sp.symbols('x y z')
        fx = sp.sympify(input('fx: '))
        fy = sp.sympify(input('fy: '))
        fz = sp.sympify(input('fz: '))
        f_xyz = sp.Matrix([fx,fy,fz])
        j = f_xyz.jacobian([x,y,z])
        return f_xyz, j
f_xyz, j = jacobian.j()
print(f_xyz, j)

point = {sp.symbols('x'):1,sp.symbols('y'):1,sp.symbols('z'):1}
Z = np.array(j.subs(point)).astype(float)
x = np.arange(0,3)
y = np.arange(0,3)
X,Y = np.meshgrid(x,y)

plt.contour(X,Y,Z, levels=80)
plt.grid()
plt.show()

#np.gradient(y,x) 
x = np.array([1,6,2,3]) #([m1,m2,m3,m4])
y = x**2   #([m_1,m_2,m_3,m_4]) #([1,36,4,9])
dy_dx = np.gradient(y,x) #([at dm1= (m_2-m_1)/m2-m1]) for dm1= (36-1)/(6-1)=7
print(dy_dx)

#Approx gradient descent step: loss=5, lr=0.1, dloss/dw=-2; update w -= lr * dloss

Loss = 5
Lr = 0.1
w = np.sqrt(Loss)
dl_dw = -2 #gradient
W_old = (dl_dw)/2
W_new = W_old - (Lr * dl_dw)
print(W_new)

x = np.array([0,1])
y = np.array([1,0])
integ = np.trapezoid(y,x)
print (integ)

#Hyperbolic deriv tanh(x)

import sympy as sp
def H_D():
    x = sp.symbols('x')
    y = sp.tanh(x)
    dy_dx = sp.diff(y,x)
    print(y, dy_dx)
    return y, dy_dx
y, dy_dx = H_D()
x1 = np.array([-2,-1,0,1,2])
f_H = np.array([float(dy_dx.subs('x', xi))for xi in x1])
print(f_H)

#hessian diagonal ax^2

import sympy as sp
from sympy import diff, symbols, hessian
def H_D():
    x, a = symbols('x a')
    y = a*x**2
    dy_dx = hessian(y,[x])
    
    return y, dy_dx 
y, dy_dx = H_D()
print(y, dy_dx)

"""

##probabality
#P(heads) fair coin 3 flips all heads

from scipy import stats
"""
#n = 3, p=1/2, success case k = 3
D = stats.binom(n=3,p=0.5)
P = D.pmf(3)#k
M = P.mean()
print(D, P, M)


import numpy as np

n,p = 3, 0.5
#simulate 10000 iterations of 3 flips of a coin
sims = np.random.binomial(n, p, 10000)
#number of iterations where k=3
p_k = np.mean(sims==3)
#mean of 3
mean_k = np.mean(sims)
#Variance of above
var_k = np.var(sims,ddof=1)
print(sims, p_k, mean_k,var_k)

#bernouli P(X=1|p=0.3)
from scipy import stats
D = stats.bernoulli(p=0.3)
P = D.pmf(1)
M = D.mean()
print(D, P, M)

#normal std , mormal P(Z<1)
from scipy import stats
D = stats.norm.cdf(1)
M = D.mean()
print(D, M)

#bayes P(A|B)= P(B|A)P(A)/P(B)
#prior =0.5, likelihood=0.9, marg=0.6
prior = 0.5 #P(A)
likelihood = 0.9 #P(B|A)
marginal = 0.6 #P(B)
posterior = (likelihood * prior) / marginal
print(posterior)

#Expected value E[X]= sum x P(x); dice roll x=1-6 eq prob
x = np.array([1,2,3,4,5,6]) #possible outcomes
P_x = np.array([1/6]*6) #probability of each outcome
E_X = np.sum(x * P_x) #expected value of a dice roll
print(E_X)

#Covariance of two vars cov(x,y)= E[(x-E[x])(y-E[y])]
x = np.array([1,1])
y = np.array([2,2])
E_x = np.mean(x)
E_y = np.mean(y)
cov_xy = np.mean((x - E_x) * (y - E_y))
print(cov_xy)


#Correlation corr(x,y) = cov(x,y) / (std(x)*std(y))
#cov = 1, std_x = 1, std_y = 2
cov_xy = 1
std_x = 1
std_y = 2
corr_xy = cov_xy / (std_x * std_y)
print(corr_xy)

#PMF
from scipy import stats
P = np.array([2,1,3,3,2,1,4,2,3,3,1,1,1]) #data
values = np.unique(P, return_counts=True)
counts = values[1]
pmf = counts / len(P)
print(pmf)

#sampling distribution
#mean of 10 samplea from normal dist with mean 0, std 1
import numpy as np
sample = np.random.normal(0,1,10)
sample_mean = np.mean(sample)
print(sample_mean)

#Mode of a dataset
from scipy import stats
data = [2,2,1,2,3,2,4,1]
mode = stats.mode(data)
print(mode)

#poisson distribution P(X=k) = (λ^k * e^-λ) / k!
from scipy import stats
lambda_ = 2
k = 0
D = stats.poisson(mu=lambda_)
P = D.pmf(k)
print(D, P)

#confidence interval for mean of normal dist with known std
import scipy.stats as stats
import numpy as np
import math
mean = 5
std = 2
n = 25
alpha = 0.05
z = stats.norm.ppf(1 - alpha/2)
margin_of_error = 0.8
ci_lower = mean - margin_of_error
ci_upper = mean + margin_of_error
print(f"Confidence Interval: [{ci_lower}, {ci_upper}]")
"""
###AI context for loss minimalization
"""
#MSE loss : y= #actual, y_pred = predicted
#pred=[1.1,1.9] #actual=[1,2]
#mean((y-y_pred)^2)
import numpy as np
y_pred = np.array([1.1, 1.9])
y = np.array([1, 2])
mse = np.mean((y - y_pred) ** 2)
print(mse)

#Gradient step for w in linear reg: loss deriv=-0.5, lr=0.01; Δw=0.005
dl_dw = -0.5
lr = 0.01
delta_w = lr * dl_dw
print(delta_w)

#softmax function for class probabilities
import numpy as np
def softmax(logits):
    exp_logits = np.exp(logits - np.max(logits)) #for numerical stability
    probabilities = exp_logits / np.sum(exp_logits)
    return probabilities
logits = np.array([0.1, 1.0, 2.0])
probs = softmax(logits)
print(probs)

#PCA idea; eigenvalues of cov matrix, largest first
import numpy as np
from sklearn.decomposition import PCA
data = np.array([[2.5, 2.4], [0.5, 0.7], [2.2, 2.9], [1.9, 2.2], [3.1, 3.0], [2.3, 2.7], [2, 1.6], [1, 1.1], [1.5, 1.6], [1.1, 0.9]])
pca = PCA(n_components=2)
pca.fit(data)
eigenvalues = pca.explained_variance_
print(eigenvalues)
"""