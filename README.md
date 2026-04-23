# Euler2DSolver

A lightweight 2D finite-volume solver for the compressible Euler equations on a uniform Cartesian grid. The code focuses on clarity and reproducibility for common CFD test cases, with multiple numerical fluxes, reconstruction schemes, and explicit time integrators. Results are stored as HDF5 and can be post-processed into static plots or animations.

## Features
- 2D Euler equations with optional gravity source term.
- Uniform structured mesh with ghost cells.
- Numerical flux schemes: Rusanov, KEP, KEEP, and Averaging.
- Reconstruction schemes: FirstOrder, MUSCL, FourthOrder, LinearPolynomial.
- Slope limiters: minMod, vanLeer, superbee, mclimiter, vanAlbada, noLimiting, or None.
- Time integration: ForwardEuler, SSPRK3, RK4.
- Boundary conditions: periodic, transmissive, dirichlet, reflective.
- Built-in test cases and HDF5 output with metadata.
- Convenience plotting and animations for density.

## Repository layout
- src/: solver source code
- src/testCases/: case definitions and initial conditions
- data/: HDF5 outputs (auto-created)
- plots/: plot and animation outputs (auto-created)

## Dependencies
Install the minimal Python dependencies:

```bash
pip install numpy h5py matplotlib
```

## Quick start
Run the main driver (loops over selected cases, schemes, and resolutions):

```bash
python src/main.py
```

The driver builds a configuration dictionary per run. Adjust values in [src/main.py](src/main.py) to select a test case, flux scheme, reconstruction method, CFL, time integrator, and resolution.

Example config fields used by the solver:

```python
config = {
	"testCaseName": "IsentropicVortex",
	"numericalFluxScheme": "KEEP",
	"reconstructionMethod": "LinearPolynomial",
	"slopeLimiter": "None",
	"cellCountX": 128,
	"cellCountY": 128,
	"CFL": 0.3,
	"timeIntegrator": "SSPRK3",
	"saveData": True,
	"saveInterval": 10,
}
```

## Available test cases
Registered in [src/testCases/__init__.py](src/testCases/__init__.py):
- IsentropicVortex
- KHInstability
- RTInstability
- ShuOsher
- SodShockTube
- TGVortex
- UniformAdvection
- UniformFlow

Each test case provides:
- `initializer`: initial condition function
- `timeFrame`: start/end time
- `boundary`: boundary configuration
- `physicsConfig`: `gamma` and `gravity`
- `domain`: x/y extents
- `parameters`: case-specific parameters

## Output data format
Simulation output is stored in an HDF5 file per run. The output path is derived from the configuration in [src/fileHandling/fileFinder.py](src/fileHandling/fileFinder.py):

```
data/<case>/<flux>/<reconstruction>_<limiter>/<integrator>/CFL<CFL>/<Nx>x<Ny>cells/solution.h5
```

HDF5 datasets and attributes:
- `solution`: shape `(nSteps, 4, Nx, Ny)`; labels `[rho, rhoU, rhoV, rhoE]`
- `time`: shape `(nSteps, 3)`; labels `[timeStep, solutionTime, computationTime]`
- Attributes include `gamma`, `domain`, `cellWidth`, `physicalCellCount`, `boundaryType`, and solver settings.

## Plotting and animations
Use [src/visualizer.py](src/visualizer.py) to create density plots and animations after a run:

```python
from visualizer import plotDensity, animateDensity

plotDensity(config, iterationIndex=-1, showContourLines=True, showOrigin=True)
animateDensity(config, showContourLines=True, showOrigin=True)
```

Outputs are saved under:

```
plots/<case>/<flux>/<reconstruction>_<limiter>/<integrator>/CFL<CFL>/<Nx>x<Ny>cells/
```

## Adding a new test case
1. Create a new folder under src/testCases/YourCaseName/.
2. Implement `case.py` returning a `testCaseConfig` dict and an `ic.py` for the initializer.
3. Register the case in [src/testCases/__init__.py](src/testCases/__init__.py).
4. Set `testCaseName` in [src/main.py](src/main.py).

## Notes
- Dirichlet boundary values are expected in conservative variables. Convert from primitive if needed.
- The solver clips non-physical densities during primitive/conservative conversion to avoid numerical issues.
- If `saveData` is False, the solver will prompt for confirmation before running.

## License
See [LICENSE](LICENSE).

## Contact
For questions, suggestions, or contributions, please reach out to
Abhishek Mukherjee - [GitHub](https://github.com/KnightBooster) - [Email](mailto:abhishekmukherjee1502@gmail.com)

## AI Usage Declaration
This project was developed with the assistance of AI tools, including ChatGPT and GitHub Copilot, for code generation and documentation. The author has reviewed and edited all AI-generated content to ensure accuracy and clarity. The final code and documentation reflect the author's intent and understanding of the project. This README file was written by the author with the help of AI for structuring and phrasing, but all technical content and decisions were made by the author.