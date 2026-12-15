"""Lab 1: exercise the team's circular-motion controller."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="enable physical robot motion")
    parser.add_argument("--radius", type=float, required=True, help="radius in metres")
    parser.add_argument("--angular-speed", type=float, required=True, help="signed controller input; positive is CCW")
    args = parser.parse_args()
    if not args.run:
        parser.print_help()
        return

    import math
    from control.MyRobot import MyRobot

    if not math.isfinite(args.radius) or args.radius <= MyRobot.AXLE_WIDTH / 2:
        parser.error("radius must exceed half the axle width")
    if not math.isfinite(args.angular_speed) or args.angular_speed == 0:
        parser.error("angular speed must be finite and nonzero")

    robot = MyRobot()
    try:
        robot.drive_circle(args.radius, args.angular_speed)
    finally:
        try:
            robot.stop_motors()
        finally:
            robot.disconnect_robot()


if __name__ == "__main__":
    main()
