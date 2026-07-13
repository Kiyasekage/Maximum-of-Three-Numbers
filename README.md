# Maximum of Three Numbers

## Overview

The Maximum of Three Numbers is a simple Python program that finds the largest number from three user inputs. The program is designed using modular programming principles by dividing the comparison process into reusable functions.

## Features

* Accepts three integer inputs from the user.
* Determines the largest number.
* Uses reusable functions to simplify comparisons.
* Demonstrates function composition and code reusability.

## Technologies Used

* Python 3

## Project Structure

```text id="3l3q5q"
Maximum-Three-Numbers/
│
├── max_three.py
└── README.md
```

## How to Run

1. Make sure Python 3 is installed.
2. Save the program as `max_three.py`.
3. Open a terminal in the project folder.
4. Run the program:

```bash id="5jglfd"
python max_three.py
```

## Example

### Input

```text id="5iihod"
Welcome to comparing three numbers
Please enter your first number : 18
Please enter your second number : 42
Please enter your third number : 27
```

### Output

```text id="6dmbd9"
Your biggest number is 42
```

Another example:

| Input      | Output |
| ---------- | ------ |
| 5, 9, 3    | 9      |
| 20, 15, 25 | 25     |
| 7, 7, 2    | 7      |

## How It Works

1. The program displays a welcome message.
2. The user enters three integer values.
3. The `max_two()` function compares two numbers and returns the larger value.
4. The `max_three()` function first compares the first two numbers using `max_two()`.
5. The larger result is then compared with the third number by calling `max_two()` again.
6. The final maximum value is returned.
7. The program displays the largest number to the user.

## Program Logic

The comparison process follows these steps:

1. Compare the first and second numbers.
2. Store the larger value.
3. Compare the stored value with the third number.
4. Return the overall largest number.

This approach demonstrates how a small, reusable function can be combined to solve a larger problem.

## Concepts Demonstrated

* Functions
* Function composition
* Return values
* User input
* Conditional statements
* Code reusability
* Modular programming

## Future Improvements

* Allow users to compare more than three numbers.
* Accept floating-point numbers in addition to integers.
* Display whether multiple numbers share the maximum value.
* Use Python's built-in `max()` function as an alternative implementation for comparison.

## Author

Created as a Python practice project to demonstrate modular programming, function reuse, and conditional logic.
