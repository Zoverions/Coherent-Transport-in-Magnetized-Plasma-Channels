# Coherent Transport in Magnetized Plasma Channels (CT-MPC)

**Laboratory demonstration of fractal transport corridors for space applications.**

## Overview
This repository contains the complete documentation, simulation code, and experimental design for the CT-MPC project—a NASA NIAC Phase I proposal to validate superluminal phase velocity and particle acceleration in structured plasma channels.

## Key Files
- `01_Documentation/NIAC_Phase_I_Proposal.md`: Full proposal.
- `02_Code/plasma_simulation/PIC_simulation.py`: Core Particle-in-Cell code.
- `03_Experimental_Design/CAD_Schematics/`: Placeholder files for lab setup.
- `04_Theoretical_Foundation/`: Mathematical derivations and constraints.

## How to Run the Simulation
1. Install dependencies: `pip install -r 02_Code/requirements.txt`
2. Run PIC simulation: `python 02_Code/plasma_simulation/PIC_simulation.py --config config.json`
3. Visualize results: `python 02_Code/plasma_simulation/visualization.py` (plotting is integrated into PIC_simulation.py)

## Citing This Work
If you use these materials, please cite:
> [Your Name], "Coherent Transport in Magnetized Plasma Channels (CT-MPC): A Laboratory Demonstration of Fractal Transport Corridors," NASA NIAC Phase I Proposal, 2026.
