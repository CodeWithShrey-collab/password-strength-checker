# Password Strength Checker

A professional command-line password analysis tool built with Python.  
This project evaluates a password against common strength indicators and provides a clear rating with actionable suggestions for improvement.

## Overview

The Password Strength Checker is designed to help users quickly assess how secure a password is. It analyzes several key characteristics such as length, character variety, and complexity, then assigns a strength rating:

- `Weak`
- `Medium`
- `Strong`

In addition to scoring, the tool explains what is missing so users can create safer passwords with better overall security.

## Features

- Analyzes password length
- Detects uppercase letters
- Detects lowercase letters
- Detects numeric characters
- Detects special symbols
- Generates a password strength score
- Classifies passwords as `Weak`, `Medium`, or `Strong`
- Provides practical improvement suggestions
- Uses secure hidden input via `getpass`

## Tech Stack

- Python 3
- Standard library modules:
  - `getpass`
  - `string`

## Project Structure

```text
password-strength-checker/
├── password_checker.py
└── README.md
```

## How It Works

The script checks whether the password includes:

- At least 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one symbol

An additional score boost is given to passwords with 12 or more characters to encourage stronger password habits.

## Installation

1. Clone or download this repository.
2. Ensure Python 3 is installed on your system.

To confirm Python is available:

```bash
python --version
```

## Usage

Run the script from the project directory:

```bash
python password_checker.py
```

You will be prompted to enter a password securely in the terminal.

## Example

```text
Password Strength Checker
Analyze your password securely in the CLI.
Enter a password to analyze:

Password Strength Report
--------------------------
Length (8+ chars): Yes
Uppercase letters: Yes
Lowercase letters: Yes
Numbers: Yes
Symbols: No

Score: 4/6
Strength: Medium

Suggestions:
- Make it 12 or more characters for better security.
- Include at least one symbol, like ! or @.
```

## Use Cases

- Learning basic Python string analysis
- Demonstrating CLI project skills
- Practicing password security concepts
- Adding a beginner-friendly cybersecurity project to a portfolio

## Future Improvements

- Add support for common-password blacklist detection
- Estimate password entropy
- Allow batch analysis of multiple passwords
- Add colorized CLI output
- Package the tool for installation with `pip`

## License

This project is open for educational and personal use.
