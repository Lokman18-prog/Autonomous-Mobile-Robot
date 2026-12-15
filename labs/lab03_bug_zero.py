"""Lab 3: run Bug 0 with the selected wall-following side."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="enable physical robot motion")
    parser.add_argument("--wall", choices=("left", "right"), required=True)
    args = parser.parse_args()
    if not args.run:
        parser.print_help()
        return

    from control.MyRobot import MyRobot

    robot = MyRobot()
    try:
        pid_goal = (40, 0, 5, 0.02, 0, 0)
        pid_wall = (45, 0, 5, 90, 0, 5)
        robot.bug_zero(0.25, args.wall, pid_goal, pid_wall)
    finally:
        try:
            robot.stop_motors()
        finally:
            robot.disconnect_robot()


if __name__ == "__main__":
    main()
