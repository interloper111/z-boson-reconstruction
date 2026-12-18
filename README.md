# Reconstructing the Z Boson from CERN Open Data

## Overview

This project reconstructs the invariant mass of muon pairs
recorded by the CMS experiment at CERN using Python.

The objective is to identify the resonance associated with
the decay of the Z boson into a muon-antimuon pair:

$$
Z^0 \rightarrow \mu^+ + \mu^-
$$

## Physics

The relativistic energy-momentum relation in natural
units ($c=1$) is

$$
E^2 = |\mathbf{p}|^2 + m^2
$$

The invariant mass of a two-particle system is obtained
from the sum of the individual four-momenta:

$$
M^2 = (p_1 + p_2)^{\mu}(p_{1} + p_{2})_{\mu}
$$

Expanding this expression gives

$$
M = \sqrt{(E_1+E_2)^2-(p_{x1}+p_{x2})^2
-(p_{y1}+p_{y2})^2-(p_{z1}+p_{z2})^2}
$$

Opposite-charge muon pairs are selected, and their invariant
masses are calculated independently from the measured energy
and momentum components.

## Results

<img width="2000" height="1200" alt="z_mass_histogram" src="https://github.com/user-attachments/assets/866896fb-e684-4041-af7d-8f342f49ac1d" />


The reconstructed invariant mass distribution exhibits a
resonance near the established Z boson mass of

$$
M_Z \approx 91.19\ \mathrm{GeV}/c^2
$$

The most populated bin is centred at 91.25 GeV/c²,
consistent with the expected resonance position.

The width of the observed distribution reflects the natural
decay width of the Z boson, detector resolution and other
experimental effects.

The supplied invariant masses are used to validate the
independent reconstruction.

## Dataset

The analysis uses a CMS educational dataset containing
100,000 dimuon events.

Source: [QuarkNet dimuon dataset](https://github.com/rrandall-canterbury/QuarkNet/blob/main/dimuon100k%20%281%29.csv)

The dataset contains the measured energy, momentum components,
electric charge and reference invariant mass of each muon pair.

## Installation

### Clone the repository:

```bash
git clone https://github.com/interloper111/z-boson-reconstruction.git
cd z-boson-reconstruction
```

### Create and activate a Python virtual environment:

**macOS and Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install the project and its dependencies:

```bash
python -m pip install -e ".[dev]"
```

### Download the dataset:

```bash
mkdir -p data/raw
curl -fL "https://raw.githubusercontent.com/rrandall-canterbury/QuarkNet/main/dimuon100k%20%281%29.csv" -o data/raw/dimuon100k.csv
```

## Running the Analysis

```bash
python -m boson.main
```

The reconstructed invariant mass histogram is saved to
`results/z_mass_histogram.png`.

## Project Structure

| Module | Responsibility |
|---|---|
| `physics.py` | Relativistic invariant mass calculations |
| `data_loader.py` | CSV loading and validation |
| `analysis.py` | Event selection and mass reconstruction |
| `plotting.py` | Scientific visualisation |
| `main.py` | Application execution |
| `tests/` | Automated tests |

## Testing and Validation

The project uses pytest to test:

- Invariant mass calculations
- Lorentz invariance
- Event selection
- CSV loading and validation
- Agreement with supplied reference masses

Run the test suite:

```bash
python -m pytest -v
```

Static code analysis is performed using Pylint:

```bash
python -m pylint src/boson
```

## Limitations

The dataset was prepared for educational purposes.
The reconstructed resonance is consistent with the Z boson
mass, but a precision measurement would require statistical
fitting, background modelling and systematic uncertainty
analysis.

## Future Work

- Poisson uncertainties on histogram counts
- Breit-Wigner resonance fitting
- Background modelling
- Estimation of the Z boson mass and statistical uncertainty
