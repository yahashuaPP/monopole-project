# Simulation review: transcript

Date: Thursday, 10 December 2026 (America/Guayaquil)

Tool calls and their raw output are left out. Messages are as written.

---

## You

*Attachment: `Simulation_monopoles.py`*

Hi there, assume you are a professional software engineer specialice in simulations, take a look at mine and grade it.

## Claude

I'll run your script first, then test whether the numbers it prints show what they're meant to show, and grade it on both.

The script runs cleanly in about 2 seconds. Next I'm checking it against exact solutions it doesn't currently use, and looking at the plots it saves.

**Grade: 70/100.** The physics and numerics are strong, but the way you check and present them undersells the work.

| Area | Weight | Score |
|---|---|---|
| Physics and numerical correctness | 40% | 9.5/10 |
| Verification and tests | 30% | 7/10 |
| Plots | 15% | 3/10 |
| Code quality | 15% | 4/10 |

The weights are my own, so if your course has a rubric, that takes priority.

**What's good**
- **Part A is accurate.** I compared it with the exact solution (a straight line on the unrolled cone). The largest position error at `1e-12` tolerance is 1.7e-11, and it shrinks steadily as you tighten the tolerance.
- **The conserved quantity and cone angle are right.**
- **Part B converges as it should.** The error falls as 1/Λ with the cutoff, and your midpoint grid approaches `dblquad` at second order in `h`.

**What to fix, in order of importance**
1. **The transverse-component test can't fail (lines 96–104).** `Irho` doesn't depend on φ, so you're only showing that cos φ sums to zero. I replaced `Irho` with 12345 and the result was still about 1e-12. Build the full Cartesian vector r×(E×B) at each point on the ring, then sum its x and y components.
2. **The `d` sweep mostly measures your cutoff.** With Λ fixed at 60, the error grows from 0.25% to 8% as `d` increases, which looks like L depends on `d`. At Λ = 60d, the three values I tried all give the same 1.01% error.
3. **You stop short of your best result.** `2*LzB(1,80) - LzB(1,40)` removes the leading 1/Λ error and gives −1 to within 7e-7, compared with 0.8% at Λ = 80.
4. **The L curve isn't an error.** L isn't conserved here, so the flat line at 1.5 is real physics. Label it that way, or readers will think the integrator failed.
5. **The plots aren't ready to submit.** None has axis labels or titles, and the x tick labels in the Part B figure overlap until they're unreadable. In the 3D plot, running to t = 40 shrinks the interesting bend near the monopole to a tiny hook.

**Code quality**
- `N=91` sets both `k` and `th` with no explanation.
- The L and J calculations are written twice. One function would do.
- You never check `sol.success`.
- The random test points have no seed.
- Replace "works, dont touch" with a short header giving the equations and units.
- If you're handing this in, cite the Stack Overflow source for the cone, or explain the construction in your own words.

The line you marked `# oops` (speed error) is correct as written.

Fixing items 1–3 and labeling the plots would put this at about 85, in my judgment.

---

## You

So which exactly changes you would make in my code, so I can understand what you said.

## Claude

I'll make the changes on a copy of your script and run it first, so what I show you is tested.

Everything runs and Part A's numbers are unchanged. Last, I'm checking that the new test really fails on a bug, and that the plots are readable.

The tick labels in the Part B figure still overlap, so I'm fixing that before sending.

*Files sent: `Simulation_monopoles_v2.py` (revised copy of your script) and `messy_B.png` (the new Part B figure).*

Here are the changes, in order of importance. I applied them to a copy, `Simulation_monopoles_v2.py`, which runs, and your original is untouched.

### 1. A transverse test that can fail
**Before,** you multiplied one fixed number by cos φ and summed around a circle. That gives zero whatever the number is.

**After,** the full 3D vector is rebuilt at each point on the ring, straight from E and B:

```python
def integrand_xyz(pos,d):
    sep=pos-np.array([0,0,d])            # from the charge to the point
    E=sep/np.linalg.norm(sep)**3
    B=pos/np.linalg.norm(pos)**3         # monopole at the origin
    return np.cross(pos,np.cross(E,B))   # r x (E x B)
```
After summing around the ring, it checks two things:
```python
assert abs(Ix)<1e-12 and abs(Iy)<1e-12      # sideways parts cancel
assert np.isclose(Iz,g(rho,z,1)/rho)        # z part agrees with your g
```
The second line is the useful one. When I deliberately flipped a sign in `g`, it stopped the script.

### 2 and 3. Remove the cutoff error
You integrate over a finite box of size Λ, so you miss a tail of about C/Λ:

- L(Λ) ≈ exact + C/Λ
- L(2Λ) ≈ exact + C/(2Λ)

Doubling the second and subtracting the first cancels C:

```python
def LzB_extrap(d,Lam):
    return 2*LzB(d,2*Lam)-LzB(d,Lam)
```
In the `d` sweep I also made the box grow with `d`:
```python
LL.append(abs(LzB_extrap(d,40*d)+1))
```
The error is now about 7e-7 for every `d`. The line is flat because the box has the same shape relative to `d` each time, so treat it as a scaling check rather than six independent confirmations.

### 4. Say that the L curve is physics
```python
plt.loglog(tols,el,'s--',label='change in L (real physics, not error)')
```

### 5. Readable plots
- All the plots in Part B and the tolerance plot now have axis labels and titles.
- The 3D plot stops at t = 8 and uses equal axis scales, so you can see the bend. The simulation still runs to 40.

### Cleanup
- `solve(tol)` runs the integrator and raises an error if it fails.
- `invariants(state)` computes L and J in one place.
- A seeded random generator makes the test points repeatable.
- A header now states the equations and units.

**Two TODOs are yours:** explain where `N=91` comes from, and add the Stack Overflow link for the cone. Both are marked in the file.

---

## You

transcript this conversation as Simulation.md
