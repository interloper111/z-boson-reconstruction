
# Reconstructing the Z Boson from CERN Open Data

## Project overview

This project reconstructs the invariant mass of pairs of muons recorded by the CMS experiment at CERN.

The objective is to identify the mass-distribution region associated with the decay

\[
Z^0\rightarrow\mu^+\mu^-.
\]

The application is implemented in Python 3 and is intended as an educational exercise in particle physics and scientific software engineering.

## Dataset

The project uses the CMS educational dimuon dataset recorded in 2010.

Source: CERN Open Data Portal, record 303.

Citation:

McCauley, Thomas (2014). *Events with two muons from 2010*. CERN Open Data Portal. DOI: 10.7483/OPENDATA.CMS.4M97.3SQ9.

The dataset is intended for education and outreach rather than precision physics analysis.

## Physics

The invariant mass is calculated using the combined four-momentum of two reconstructed muons:

\[
M^2=(E_1+E_2)^2-|\mathbf p_1+\mathbf p_2|^2
\]

in natural units.

The application selects opposite-charge muon pairs, calculates their invariant masses and produces a histogram.

## Requirements

- Python 3.11 or later
- NumPy
- Matplotlib
- pytest
- Pylint

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the application and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Dataset preparation

Download `dimuon100k.csv` from CERN Open Data record 303.

Place it in:

```text
data/raw/dimuon100k.csv
```

## Running the application

```bash
python -m boson.main
```

The generated histogram is saved to:

```text
results/z_mass_histogram.png
```

## Running tests

```bash
python -m pytest -v
```

## Static analysis

```bash
python -m pylint src/boson
```

## Software design

The application separates data loading, physical calculations, event analysis and plotting.

The design addresses the following ISO/IEC 25010:2023 quality characteristics:

- Maintainability
- Functional suitability
- Performance efficiency

The implementation also considers relevant SOLID and GRASP principles.

## Scientific limitations

The dataset was prepared for education and outreach.

The reconstruction identifies a mass-distribution peak associated with Z boson production, but it does not constitute a precision measurement.

The initial implementation does not include a complete background model, detector corrections or systematic uncertainty analysis.

## Future development

Potential extensions include a statistical fit to the Z peak, vectorised reconstruction, uncertainty estimation and comparisons between reconstruction methods.
