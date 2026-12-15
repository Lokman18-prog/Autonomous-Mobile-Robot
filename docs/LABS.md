# Lab guide

## Lab 1 — Motion control


The circular-motion controller computes different wheel speeds for the inner and outer wheels and accumulates heading changes to stop near a full turn. My contribution focused on clockwise and counterclockwise circles. The rectangle and triangle were my teammate's work and are not included as portfolio implementations.

## Lab 2 — Feedback control


The team exercise used LiDAR, encoder and compass PID routines. My teammate led this lab. The included sequence is provided for context and uses the historical controller's gains.

## Lab 3 — Bug 0


Goal seeking uses camera landmark detection and forward LiDAR readings. Wall following uses side-range feedback and switches back to goal seeking when the landmark is detected. The driver supports left and right wall selection.

## Lab 4 — Task 1 localization


Three measured landmark distances are used to estimate an (x, y) position by trilateration. The position is mapped to a cell in a 4 × 4 grid. The standalone script includes a synthetic offline example, stationary diagnostics and an opt-in physical search. Task 2 is outside my claimed contribution.

## Validation


The supplied files are historical versions. The physical robot was not rerun while assembling this portfolio. The offline unit tests check geometry using synthetic distances, not sensor accuracy or hardware performance.
