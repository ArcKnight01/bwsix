# bwsix – Navigation Block for AUV Challenge

## Overview
**bwsix** contains Python notebooks and modules used to develop the navigation block for the MIT BWSI AUV Challenge. It was part of the edX course curriculum, focusing on topics such as object‑oriented programming, virtual AUV simulation, rudder control, buoy field simulation and sensor modelling.  Although originally used to prototype navigation algorithms, the final Sinkers vehicle uses an updated codebase; this repo remains for documentation purposes.

## Relation to Sinkers
This repository holds legacy/shared code written during the early stages of the Sinkers project.  For the complete AUV flight software and hardware interface, see the main [Sinkers](https://github.com/ArcKnight01/Sinkers) repository.  The navigation lessons here informed the autonomy module of Sinkers but are **not** identical to the deployed code.

## Repository Structure
The `navigation_block` directory contains numbered folders corresponding to weekly modules.  Examples include:

- `1_python_in_the_auv_challenge/3_object_oriented_programming` – introduction to classes and objects.
- `2_make_your_virtual_auv` – building a virtual AUV for simulation.
- `3_steering_the_auv/controlling_the_rudder` – controlling rudder angles with PID loops.
- `5_buoy_field_simulator` – simulating buoy patterns for navigation tasks.
- `6_simulating_sensors` – modelling sonar and camera sensors.

These folders comprise Jupyter notebooks (`.ipynb`) and helper scripts.  There is no unified executable; rather, each lesson builds on prior work.

## Installation & Usage
To experiment with the notebooks:

1. Clone the repo:

   ```bash
   git clone https://github.com/ArcKnight01/bwsix.git
   cd bwsix/navigation_block
   ```

2. Install required Python packages.  At minimum you’ll need `numpy`, `matplotlib` and `opencv‑python`.  It is recommended to create a `virtualenv` or `conda` environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install jupyter numpy matplotlib opencv-python
   ```

3. Launch Jupyter Lab or Notebook and open the `.ipynb` files:

   ```bash
   jupyter lab
   ```

4. Work through the lessons; many notebooks include simulation cells and exercises.

## License and Acknowledgements
This repository is also licensed under the MIT License.  It was developed as part of the MIT BWSI edX course and remains a valuable learning resource for robotics and controls
