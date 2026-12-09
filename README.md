<h1 align="center">bwsix</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.8-3776AB" alt="Python 3.8" /></a>
</p>

Coursework for the Beaver Works Summer Institute (BWSI) AUV Challenge: a staged virtual AUV and buoy-field simulator (navigation block) plus OpenCV imaging experiments.

**Key Dependencies:** [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [utm](https://pypi.org/project/utm/), [OpenCV](https://opencv.org/), [Pillow](https://python-pillow.org/)

## Installation

```bash
pip install numpy matplotlib utm opencv-python pillow
```

## Usage

Each exercise folder is self-contained; run its test script from inside that folder so the local `BWSI_*.py` modules are imported, for example:

```bash
cd navigation_block/3_steering_the_auv/controlling_the_rudder/1_driving_the_turning_circle
python test.py
```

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

## Key Files

- `navigation_block/**/BWSI_AUV.py`: Virtual AUV class, extended step by step across the exercises.
- `navigation_block/5_buoy_field_simulator/**/BWSI_BuoyField.py`: Buoy field simulator.
- `navigation_block/6_simulating_sensors/**/BWSI_Laser.py`: Simulated laser sensor.
- [`cv2tests/`](cv2tests/): Imaging starter code; [`cv2tests/Images/`](cv2tests/Images/) holds test images for the lab.

## Authors and Contributors

- Aidan Carrier (ArcKnight01)

## Notes

- `lab8/` is a separate, untracked git clone of a third-party repository and is not part of this repository.
