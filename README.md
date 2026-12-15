# Autonomous Mobile Robot

**Python · Robotics · LiDAR · Computer Vision · PID Control**

USF Control of Mobile Robots (CDA 4621) coursework on a differential-drive HamBot. The labs cover motion control, feedback, Bug 0 navigation and landmark-based localization.

## My contributions

- **Lab 1 — Circular motion.** Implemented clockwise and counterclockwise circle behavior using differential wheel speeds and heading feedback.
- **Lab 3 — Bug 0 navigation.** Worked on goal seeking and wall following using camera landmarks and LiDAR readings.
- **Lab 4, Task 1 — Localization.** Implemented a three-landmark trilateration workflow to estimate the robot's position and grid cell.

Lab 2 is included for team context and was led by my teammate. The Lab 1 rectangle and triangle were also teammate contributions. See [credits](CREDITS.md).

## Repository guide

| Path | Purpose |
| --- | --- |
| [control/MyRobot.py](control/MyRobot.py) | Historical shared controller for motion, PID and Bug 0. |
| [labs/lab01_circles.py](labs/lab01_circles.py) | Portfolio CLI for circular motion. |
| [labs/lab02_pid_team.py](labs/lab02_pid_team.py) | Teammate-led PID sequence, included for context. |
| [labs/lab03_bug_zero.py](labs/lab03_bug_zero.py) | Portfolio CLI for left/right wall following. |
| [labs/lab04_localization.py](labs/lab04_localization.py) | Standalone Task 1 trilateration, diagnostics and robot mode. |
| [tests/test_localization.py](tests/test_localization.py) | Offline checks of the geometric calculation. |

## Try the offline example

From the repository root, with Python 3.8 or newer:

```bash
python -m labs.lab04_localization
python -m unittest discover -s tests
```

The default localization example uses synthetic distances and does not initialize a robot. The grid assumes 0.6096 m cells and landmark centers at the corners. Adjust the coordinates for a different field.

## Physical HamBot

The [HamBot platform](https://github.com/CJHRobotics/HamBot) supplies the external `robot_systems` library. It is not bundled here. Use a compatible robot installation and check its API, sensor calibration and motor limits before running historical coursework.

The Lab 1–3 motion CLIs require an explicit `--run` flag. Read `--help` first. Physical localization requires calibrated hue, camera alignment and landmark radius values; `--localize` moves the robot. Keep the test area clear and be ready to stop the robot.

```bash
python -m labs.lab01_circles --help
python -m labs.lab03_bug_zero --help
python -m labs.lab04_localization --help
```

## Evidence and limitations

The code is based on supplied historical lab files. The CLI wrappers and offline tests were added for this portfolio. Physical experiments have not been rerun for this repository. Sensor thresholds and PID gains are environment-specific. See the [lab guide](docs/LABS.md) for scope and attribution.
