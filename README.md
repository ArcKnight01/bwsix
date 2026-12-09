<h1 align="center">bwsix</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.8-3776AB" alt="Python 3.8" /></a>
</p>

Navigation block for the MIT Beaver Works Summer Institute (BWSI) AUV Challenge: a staged virtual AUV and buoy-field simulator plus OpenCV imaging experiments.

**Key Dependencies:** [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [utm](https://pypi.org/project/utm/), [OpenCV](https://opencv.org/), [Pillow](https://python-pillow.org/)

**bwsix** contains Python notebooks and modules used to develop the navigation block for the MIT BWSI AUV Challenge. It was part of the edX course curriculum, focusing on topics such as object-oriented programming, virtual AUV simulation, rudder control, buoy field simulation and sensor modelling. Although originally used to prototype navigation algorithms, the final Sinkers vehicle uses an updated codebase; this repo remains for documentation purposes.

**Relation to Sinkers:** This repository holds legacy/shared code written during the early stages of the Sinkers project. For the complete AUV flight software and hardware interface, see the main [Sinkers](https://github.com/ArcKnight01/Sinkers) repository. The navigation lessons here informed the autonomy module of Sinkers but are **not** identical to the deployed code.

## Installation

Clone the repo:

```bash
git clone https://github.com/ArcKnight01/bwsix.git
cd bwsix/navigation_block
```

Install the required Python packages. At minimum you'll need `numpy`, `matplotlib` and `opencv-python`. It is recommended to create a `virtualenv` or `conda` environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install jupyter numpy matplotlib opencv-python
```

The full set of packages imported by the code:

```bash
pip install numpy matplotlib utm opencv-python pillow
```

## Usage

Each exercise folder is self-contained; run its test script from inside that folder so the local `BWSI_*.py` modules are imported, for example:

```bash
cd navigation_block/3_steering_the_auv/controlling_the_rudder/1_driving_the_turning_circle
python test.py
```

To experiment with the notebooks, launch Jupyter Lab or Notebook and open the `.ipynb` files:

```bash
jupyter lab
```

Work through the lessons; many notebooks include simulation cells and exercises. There is no unified executable; rather, each lesson builds on prior work.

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

- `1_python_in_the_auv_challenge/3_object_oriented_programming`: Introduction to classes and objects.
- `2_make_your_virtual_auv`: Building a virtual AUV for simulation.
- `3_steering_the_auv/controlling_the_rudder`: Controlling rudder angles with PID loops.
- `5_buoy_field_simulator`: Simulating buoy patterns for navigation tasks.
- `6_simulating_sensors`: Modelling sonar and camera sensors.

## Key Files

- `navigation_block/**/BWSI_AUV.py`: Virtual AUV class, extended step by step across the exercises.
- `navigation_block/5_buoy_field_simulator/**/BWSI_BuoyField.py`: Buoy field simulator.
- `navigation_block/6_simulating_sensors/**/BWSI_Laser.py`: Simulated laser sensor.
- [`cv2tests/`](cv2tests/): Imaging starter code; [`cv2tests/Images/`](cv2tests/Images/) holds test images for the lab.

## References

- [Sinkers](https://github.com/ArcKnight01/Sinkers): Main AUV flight software and hardware interface repository.

## Authors and Contributors

- Aidan Carrier (ArcKnight01)
- Developed as part of the MIT BWSI edX course, and remains a valuable learning resource for robotics and controls.

## License

This repository is also licensed under the MIT License.

## Notes

- `lab8/` is a separate, untracked git clone of a third-party repository and is not part of this repository.
