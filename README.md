<h1 align="center">bwsix</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.8-3776AB" alt="Python 3.8" /></a>
</p>

**Key Dependencies:** [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [utm](https://pypi.org/project/utm/), [OpenCV](https://opencv.org/), [Pillow](https://python-pillow.org/)

## Table of Contents

- [Overview](#overview)
- [Relation to Sinkers](#relation-to-sinkers)
- [Repository Structure](#repository-structure)
- [Installation & Usage](#installation--usage)
- [License and Acknowledgements](#license-and-acknowledgements)
- [Dependencies](#dependencies)
- [File Structure](#file-structure)
- [Key Files](#key-files)
- [References](#references)
- [Notes](#notes)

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

## Dependencies

- `numpy`, `matplotlib`, `utm`, `hashlib` (standard library) for the navigation block
- `opencv-python` (`cv2`), `Pillow` for `cv2tests/`
- No `requirements.txt` is provided; the list above is taken from the imports.

## File Structure

```text
bwsix/
├── cv2tests/
│   ├── Images/
│   ├── camPix.py
│   ├── color_id.py
│   ├── cv2test.py
│   ├── cv2test2.py
│   ├── noise.py
│   ├── ReadMe.txt
│   └── *.jpg / *.png
├── navigation_block/
│   ├── 1_python_in_the_auv_challenge/
│   ├── 2_make_your_virtual_auv/
│   ├── 3_steering_the_auv/
│   ├── 4_adding_the_buoys/
│   ├── 5_buoy_field_simulator/
│   └── 6_simulating_sensors/
└── README.md
```

The `navigation_block` directory contains numbered folders corresponding to weekly modules, for example:

## Key Files

- `navigation_block/**/BWSI_AUV.py`: Virtual AUV class, extended step by step across the exercises.
- `navigation_block/5_buoy_field_simulator/**/BWSI_BuoyField.py`: Buoy field simulator.
- `navigation_block/6_simulating_sensors/**/BWSI_Laser.py`: Simulated laser sensor.
- [`cv2tests/`](cv2tests/): Imaging starter code; [`cv2tests/Images/`](cv2tests/Images/) holds test images for the lab.

## References

- [Sinkers](https://github.com/ArcKnight01/Sinkers): Main AUV flight software and hardware interface repository.

## Notes

- `lab8/` is a separate, untracked git clone of a third-party repository and is not part of this repository.

## Notes

- The README from before the coding-standards reformat is kept as [`README_OLD.md`](README_OLD.md).
