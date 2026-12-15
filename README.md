# Autonomous Mobile Robot

**Python · Robotics · Computer Vision · Navigation**

A USF Control of Mobile Robots (CDA 4621) project exploring motion control, obstacle avoidance and landmark-based localization on a differential-drive robot.

## My contributions

- **Circular motion** — Implemented clockwise and counterclockwise trajectories using encoder and compass feedback.
- **Autonomous navigation** — Developed the Bug 0 navigation behavior using camera-based goal detection and LiDAR obstacle observations.
- **Localization** — Implemented trilateration to estimate the robot’s position from landmark distances and identify its grid cell.

## Project guide

- [Lab overview](docs/LABS.md) describes the tasks and the division of work.
- [Credits and references](CREDITS.md) records team contributions and course references.

## Technical focus

The work combines sensor feedback, state-machine navigation and geometric localization. The navigation behavior switches between moving toward the goal and following an obstacle boundary.

This repository contains portfolio documentation. The referenced course example is linked in the credits.
