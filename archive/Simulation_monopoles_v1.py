# monopole sims  (ps9)  -- works, dont touch
import numpy as np
from scipy.integrate import solve_ivp, dblquad
import matplotlib.pyplot as plt

N=91
k=0.5+N/100
th=np.radians(30+N/2)
print(k,th)

# ---------- part A ----------
def f(t,y):
    x=y[0];yy=y[1];z=y[2]
    vx=y[3];vy=y[4];vz=y[5]
    r=(x**2+yy**2+z**2)**0.5
    # v cross r
    cx=vy*z-vz*yy
    cy=vz*x-vx*z
    cz=vx*yy-vy*x
    return [vx,vy,vz,k*cx/r**3,k*cy/r**3,k*cz/r**3]

y0=[1,0,0,np.cos(th),np.sin(th),0]
sol=solve_ivp(f,[0,40],y0,rtol=1e-12,atol=1e-12,method='DOP853',t_eval=np.linspace(0,40,3000))
X=sol.y[0];Y=sol.y[1];Z=sol.y[2];VX=sol.y[3];VY=sol.y[4];VZ=sol.y[5]
R=np.sqrt(X**2+Y**2+Z**2)
Lx=Y*VZ-Z*VY
Ly=Z*VX-X*VZ
Lz=X*VY-Y*VX
Jx=Lx-k*X/R
Jy=Ly-k*Y/R
Jz=Lz-k*Z/R
JJ=np.sqrt(Jx[0]**2+Jy[0]**2+Jz[0]**2)
print("J=",JJ)
alpha=np.arccos(k/JJ)
print("alpha deg",np.degrees(alpha))
ux=-Jx[0]/JJ;uy=-Jy[0]/JJ;uz=-Jz[0]/JJ   # axis
ang=np.degrees(np.arccos((X*ux+Y*uy+Z*uz)/R))
print("angle min max",ang.min(),ang.max())

# cone (copy paste from stack overflow lol)
u=np.array([ux,uy,uz])
a=np.cross(u,[0,0,1]);a=a/np.linalg.norm(a)
b=np.cross(u,a)
s,p=np.meshgrid(np.linspace(0,R.max(),15),np.linspace(0,6.3,40))
CX=s*(np.cos(alpha)*ux+np.sin(alpha)*(np.cos(p)*a[0]+np.sin(p)*b[0]))
CY=s*(np.cos(alpha)*uy+np.sin(alpha)*(np.cos(p)*a[1]+np.sin(p)*b[1]))
CZ=s*(np.cos(alpha)*uz+np.sin(alpha)*(np.cos(p)*a[2]+np.sin(p)*b[2]))
fig=plt.figure()
ax=fig.add_subplot(111,projection='3d')
ax.plot(X,Y,Z)
ax.plot_surface(CX,CY,CZ,alpha=0.2)
ax.plot([0],[0],[0],'r*')
#ax.set_zlim(-10,10)
plt.savefig('messy_A_traj.png')

# tolerances
tols=[1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11,1e-12]
ev=[];ej=[];el=[]
for tol in tols:
    s=solve_ivp(f,[0,40],y0,rtol=tol,atol=tol,method='DOP853',t_eval=np.linspace(0,40,3000))
    x,y,z,vx,vy,vz=s.y
    r=np.sqrt(x*x+y*y+z*z)
    lx=y*vz-z*vy; ly=z*vx-x*vz; lz=x*vy-y*vx
    jx=lx-k*x/r; jy=ly-k*y/r; jz=lz-k*z/r
    ev.append(max(abs(np.sqrt(vx**2+vy**2+vz**2)-1)))   # oops
    ej.append(max(np.sqrt((jx-jx[0])**2+(jy-jy[0])**2+(jz-jz[0])**2))/JJ)
    L0=np.sqrt(lx[0]**2+ly[0]**2+lz[0]**2)
    el.append(max(np.sqrt((lx-lx[0])**2+(ly-ly[0])**2+(lz-lz[0])**2))/L0)
    print(tol,ev[-1],ej[-1],el[-1])
plt.figure()
plt.loglog(tols,ev,'o-',label='v')
plt.loglog(tols,ej,'o-',label='J')
plt.loglog(tols,el,'o-',label='L')
plt.legend()
plt.savefig('messy_A_tol.png')

# ---------- part B ----------
# units 4pi eps0=1, mu0 eps0=1, q=qm=1. answer should be -1
def g(rho,z,d):
    R3=(rho**2+(z-d)**2)**1.5
    Er=rho/R3
    Ez=(z-d)/R3
    r=np.sqrt(rho**2+z**2)
    rE=(rho*Er+z*Ez)/r
    return 2*np.pi*rho*(Ez-z/r*rE)/r

def LzB(d,Lam):
    tot=0
    # split at z=0 and z=d because of singularities
    v1=dblquad(lambda rho,z: g(rho,z,d),-Lam,0,0,Lam,epsabs=1e-9,epsrel=1e-9)[0]
    v2=dblquad(lambda rho,z: g(rho,z,d),0,d,0,Lam,epsabs=1e-9,epsrel=1e-9)[0]
    v3=dblquad(lambda rho,z: g(rho,z,d),d,Lam,0,Lam,epsabs=1e-9,epsrel=1e-9)[0]
    return (v1+v2+v3)/(4*np.pi)

# transverse comps vanish? check x comp w/ phi integral
for i in range(3):
    rho=np.random.rand()*3+.1; z=np.random.rand()*6-3
    R3=(rho**2+(z-1)**2)**1.5
    Er=rho/R3; Ez=(z-1)/R3
    r=np.sqrt(rho**2+z**2)
    rE=(rho*Er+z*Ez)/r
    Irho=(Er-rho/r*rE)/r
    ph=np.linspace(0,2*np.pi,64,endpoint=False)
    print("Irho",Irho,"int Ix dphi",sum(Irho*np.cos(ph))*2*np.pi/64)

# several d
dd=[0.25,0.5,1,2,4,8]
LL=[]
for d in dd:
    LL.append(LzB(d,60)+1)
    print("d",d,LL[-1])

# cutoff
cc=[5,10,20,40,80]
CC=[]
for c in cc:
    CC.append(abs(LzB(1,c)+1))
    print("cutoff",c,CC[-1])

# grid (midpoint) -- slow for small h!!
def grid(d,Lam,h):
    nr=int(Lam/h); nz=int(2*Lam/h)
    rho=(np.arange(nr)+0.5)*h
    tot=0
    for i in range(nz):
        z=-Lam+(i+0.5)*h
        tot+=g(rho,z,d).sum()*h*h
    return tot/(4*np.pi)
ref=LzB(1,20)
hh=[0.2,0.1,0.05,0.025]
GG=[]
for h in hh:
    GG.append(abs(grid(1,20,h)-ref))
    print("h",h,GG[-1])

plt.figure()
plt.subplot(131);plt.semilogx(dd,LL,'o-')
plt.subplot(132);plt.loglog(cc,CC,'o-')
plt.subplot(133);plt.loglog(hh,GG,'o-')
plt.savefig('messy_B.png')
