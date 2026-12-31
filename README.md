<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/walk-small-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/walk-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/walk-dark.svg">
  <img width="100%" src="./assets/walk.svg" alt="Wenyue Fan — Statistical physics and GPU computing. A random walk on a quasiperiodic tiling.">
</picture>

I’m a postdoctoral researcher at the **Chinese Academy of Sciences**. I earned my PhD in statistical physics from a university in Beijing.

**How long does it take a particle to escape a pore?** I study how the answer depends on the particle’s own motion and the rearrangement of the network around it.

During my PhD, I derived an effective diffusion coefficient for soft-walled channels and tested the theory in simulations. I now study networks that change as particles move through them. Tracking more particles over longer times led me to parallel computing. I also work on **GPU kernels and AI infrastructure**.

## Research and projects

<img align="right" width="18%" src="./assets/lattice.svg" alt="A walk on a lattice with missing bonds">

### Particle transport in evolving networks

I built a Monte Carlo simulator for random walks on two-dimensional lattices. By varying how often bonds open and close and how particles interact with boundaries, I study when particles become trapped and how they escape.

My parallel C implementation ran **about 70× faster** than the Python prototype with the same model and parameters.

[Related C++ simulations](https://github.com/fanwenyue12345/quasiperiodic-random-walks) · [Fixed bonds](https://github.com/fanwenyue12345/quasiperiodic-random-walks/tree/main/fix_lattice) · [Changing bonds](https://github.com/fanwenyue12345/quasiperiodic-random-walks/tree/main/dynamic_ref)

<img align="right" width="18%" src="./assets/shear.svg" alt="A fiber network before and after shear">

### Fiber mechanics and reduced-order models

I model how fibers stretch and bend under shear and use the FIRE algorithm to find the network’s equilibrium configuration. I’m testing how accurately a few deformation modes, extracted with proper orthogonal decomposition (POD), can reconstruct the motion of individual nodes.

<img align="right" width="18%" src="./assets/escape.svg" alt="A particle escaping through a gap in a fiber network">

### Escape rates in contracting networks

Molecular motors pull fibers together, changing the shape of the pores between them. I record when particles first leave a pore and am developing a physics-informed neural network (PINN) to infer how escape rates vary with motor activity and applied strain.

[Separate tutorial · Solving 1D diffusion with a PINN](https://github.com/fanwenyue12345/pinn-diffusion-pytorch) · [Reference results](https://github.com/fanwenyue12345/pinn-diffusion-pytorch/tree/main/example_run)

<img align="right" width="18%" src="./assets/tiles.svg" alt="Matrix tiles distributed across parallel processing blocks">

### GPU computing

I use CUDA and Triton to optimize GPU kernels for large language model inference.

[Attention studies](https://github.com/fanwenyue12345/AI-Model-and-Operator-Studies) · [High-performance computing notes](https://github.com/fanwenyue12345/AI-Infra-Knowledge-Base)

<details>
<summary><b>Other projects</b> · Research automation, reinforcement learning and nanomaterials</summary>

- **Research automation** — I use Multica and GitHub to coordinate agents that run simulations, analyze data and independently check results. I define the research questions, assess the evidence and review the conclusions.
- **Reinforcement learning** — I compared fixed strategies, trend-following strategies and Q-learning in a stochastic environment with negative expected returns, measuring survival probabilities and time to bankruptcy.
- **Zigzag silver nanowires** — I varied the solution composition to study why silver nanowires periodically change direction as they grow. I used a reaction–diffusion model to explain the transition from straight to zigzag growth.

</details>

## Research funding

I received special funding from the China Postdoctoral Science Foundation in 2025.

---

The cover shows a 34-step random walk on an Ammann–Beenker tiling. [Reproduce the walk in Python](./walk.py)
