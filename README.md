# EOIR Tracking Simulation

Educational electro-optical/infrared image-plane tracking simulation for a fictional research camera. It follows a bright synthetic object in pixel coordinates and evaluates smoothing and gimbal-centering behavior.

## Features

- Synthetic image-plane centroid motion
- Measurement noise and intermittent occlusion
- Alpha-beta pixel tracker
- Simple bounded gimbal-centering loop
- Pixel RMSE, availability, and pointing-error metrics
- CSV/JSON outputs, tests, and CI

## Run

```bash
python eoir.py --frames 300 --output artifacts
python -m unittest discover -s tests -v
```

The simulation contains no real imagery, recognition models, or operational target data.