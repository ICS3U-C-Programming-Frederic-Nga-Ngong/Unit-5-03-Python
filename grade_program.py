#!/usr/bin/env python3
# Created By: Fred
# Date: Feb 18 2008
#


def calc_mark(level_str):
    match level_str:

        # Give each level its own percentage.
        case "4+":
            percentage = 98
        case "4":
            percentage = 91
        case "4-":
            percentage = 83
        case "3+":
            percentage = 78
        case "3":
            percentage = 75
        case "3-":
            percentage = 71
        case "2+":
            percentage = 68
        case "2":
            percentage = 65
        case "2-":
            percentage = 61
        case "1+":
            percentage = 58
        case "1":
            percentage = 55
        case "1-":
            percentage = 51
        case _:
            percentage = -1
    return percentage


def main():

    # Get level mark from the user.
    level_str = input("Enter the level you want to convert to percentage: ")
    mark = calc_mark(level_str)

    # Catches invalid input.
    if mark == -1:
        print("{} is not a valid level. Please, enter a new one".format(level_str))

    # Return the percentage with its level.
    else:
        print("Level {} has a middle percentage of {}%".format(level_str, mark))


if __name__ == "__main__":

    main()
