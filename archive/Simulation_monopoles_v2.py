# Monopole simulations (ps9)
# A: charge in a monopole field,  dv/dt = k (v x r)/r^3,  k = q*g/m
# B: z angular momentum of the fields of a charge at z=d and a monopole at the origin
#    units 4*pi*eps0 = 1, mu0*eps0 = 1, q = qm = 1; exact answer is -1
import numpy as np
from scipy.integrate import solve_ivp, dblquad
import matplotlib.pyplot as plt

N=91   # sets k and th below  (TODO: say where 91 comes from)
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

def solve(tol):
    s=solve_ivp(f,[0,40],y0,rtol=tol,atol=tol,method='DOP853',t_eval=np.linspace(0,40,3000))
    if not s.success:
        raise RuntimeError(s.message)
    return s

def invariants(state):
    pos=state[:3].T; vel=state[3:].T
    L=np.cross(pos,vel)
    J=L-k*pos/np.linalg.norm(pos,axis=1)[:,None]
    return L,J

y0=[1,0,0,np.cos(th),np.sin(th),0]
sol=solve(1e-12)
X,Y,Z=sol.y[:3]
R=np.sqrt(X**2+Y**2+Z**2)
L,J=invariants(sol.y)
JJ=np.linalg.norm(J[0])
print("J=",JJ)
alpha=np.arccos(k/JJ)
print("alpha deg",np.degrees(alpha))
ux,uy,uz=-J[0]/JJ   # cone axis
ang=np.degrees(np.arccos((X*ux+Y*uy+Z*uz)/R))
print("angle min max",ang.min(),ang.max())

# cone: u is the axis, a and b are unit vectors perpendicular to u and each other.
# A point at distance s from the tip is s*(cos(alpha)*u + sin(alpha)*(cos(p)*a + sin(p)*b))
# TODO: add the Stack Overflow link you used
near=sol.t<=8   # plot only the part where the path bends
u=np.array([ux,uy,uz])
a=np.cross(u,[0,0,1]);a=a/np.linalg.norm(a)
b=np.cross(u,a)
s,p=np.meshgrid(np.linspace(0,R[near].max(),15),np.linspace(0,2*np.pi,40))
CX=s*(np.cos(alpha)*ux+np.sin(alpha)*(np.cos(p)*a[0]+np.sin(p)*b[0]))
CY=s*(np.cos(alpha)*uy+np.sin(alpha)*(np.cos(p)*a[1]+np.sin(p)*b[1]))
CZ=s*(np.cos(alpha)*uz+np.sin(alpha)*(np.cos(p)*a[2]+np.sin(p)*b[2]))
fig=plt.figure()
ax=fig.add_subplot(111,projection='3d')
ax.plot(X[near],Y[near],Z[near])
ax.plot_surface(CX,CY,CZ,alpha=0.2)
ax.plot([0],[0],[0],'r*')
ax.set_aspect('equal')
ax.set_xlabel('x');ax.set_ylabel('y');ax.set_zlabel('z')
ax.set_title('Trajectory on its cone, t = 0 to 8')
plt.savefig('messy_A_traj.png')

# tolerances
tols=[1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11,1e-12]
ev=[];ej=[];el=[]
for tol in tols:
    s=solve(tol)
    speed=np.linalg.norm(s.y[3:],axis=0)
    L,J=invariants(s.y)
    ev.append(np.max(abs(speed-1)))
    ej.append(np.max(np.linalg.norm(J-J[0],axis=1))/np.linalg.norm(J[0]))
    el.append(np.max(np.linalg.norm(L-L[0],axis=1))/np.linalg.norm(L[0]))
    print(tol,ev[-1],ej[-1],el[-1])
plt.figure()
plt.loglog(tols,ev,'o-',label='speed error')
plt.loglog(tols,ej,'o-',label='J error')
plt.loglog(tols,el,'s--',label='change in L (real physics, not error)')
plt.xlabel('solver tolerance (rtol = atol)')
plt.ylabel('max deviation from t = 0')
plt.title('Conservation checks')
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

# error from the cutoff goes like 1/Lam, so combining Lam and 2*Lam cancels it
def LzB_extrap(d,Lam):
    return 2*LzB(d,2*Lam)-LzB(d,Lam)

# transverse components: build the full vector r x (E x B) and integrate over a ring
def integrand_xyz(pos,d):
    sep=pos-np.array([0,0,d])
    E=sep/np.linalg.norm(sep)**3
    B=pos/np.linalg.norm(pos)**3
    return np.cross(pos,np.cross(E,B))

rng=np.random.default_rng(0)
ph=np.linspace(0,2*np.pi,64,endpoint=False)
for i in range(3):
    rho=rng.uniform(0.1,3.1); z=rng.uniform(-3,3)
    ring=np.array([integrand_xyz(np.array([rho*np.cos(p),rho*np.sin(p),z]),1) for p in ph])
    Ix,Iy,Iz=ring.sum(axis=0)*2*np.pi/64
    print("Ix",Ix,"Iy",Iy,"Iz",Iz,"from g",g(rho,z,1)/rho)
    assert abs(Ix)<1e-12 and abs(Iy)<1e-12
    assert np.isclose(Iz,g(rho,z,1)/rho)

# several d
dd=[0.25,0.5,1,2,4,8]
LL=[]
for d in dd:
    LL.append(abs(LzB_extrap(d,40*d)+1))   # cutoff scales with d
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
print("extrapolated error, d=1:",LzB_extrap(1,40)+1)
ref=LzB(1,20)
hh=[0.2,0.1,0.05,0.025]
GG=[]
for h in hh:
    GG.append(abs(grid(1,20,h)-ref))
    print("h",h,GG[-1])

fig,axs=plt.subplots(1,3,figsize=(13,4))
axs[0].loglog(dd,LL,'o-');axs[0].set_ylim(1e-8,1e-4)
axs[0].set(xlabel='d (cutoff = 40d, extrapolated)',ylabel='|Lz + 1|',title='Different separations')
axs[1].loglog(cc,CC,'o-')
axs[1].set(xlabel='cutoff (d = 1)',ylabel='|Lz + 1|',title='Cutoff convergence')
axs[2].loglog(hh,GG,'o-')
axs[2].set(xlabel='grid spacing h',ylabel='|grid - dblquad|',title='Grid convergence')
for ax,ticks in zip(axs,[dd,cc,hh]):   # label only the values actually used
    ax.set_xticks(ticks,[str(t) for t in ticks])
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
plt.tight_layout()
plt.savefig('messy_B.png',dpi=150)
