# GitHub Copilot Pull Requests & Reviews

A Python-based data analysis pipeline demonstrating professional PR workflows and code review practices with GitHub Copilot.

## Overview

This project provides a modular data processing system with:
- CSV data loading and validation
- Data cleaning and standardization
- Statistical analysis
- Report generation

## Features

- **Modular Architecture**: Separated concerns across utils, cleaners, analyzers, and reporters
- **Type Safety**: Full type hints for better code reliability
- **Error Handling**: Comprehensive exception handling and validation
- **Logging**: Application-wide logging with configurable levels
- **Pure Python**: Uses only built-in libraries (csv, os, math, statistics, argparse, datetime, logging)

## Project Structure

```
github-copilot-pull-requests-reviews/
├── main.py                 # CLI entry point
├── analyzer.py             # Data analysis functions
├── data_cleaner.py         # Data cleaning operations
├── report_generator.py     # Report formatting and output
├── utils/                  # Utility modules
│   ├── __init__.py
│   ├── data_utils.py       # CSV operations
│   ├── math_utils.py       # Mathematical functions
│   └── logging_utils.py    # Logging configuration
└── data/                   # Sample data files
    └── sample.csv
```

## Installation

No external dependencies required. Uses Python 3.7+ standard library.

```bash
git clone https://github.com/<username>/github-copilot-pull-requests-reviews.git
cd github-copilot-pull-requests-reviews
```

## Usage

Basic usage:
```bash
python main.py data/sample.csv
```

With output file:
```bash
python main.py data/sample.csv data/cleaned_output.csv
```

## Development

This project demonstrates best practices for:
- Writing clean, maintainable Python code
- Using GitHub Copilot for code generation
- Creating professional PR descriptions
- Applying code review feedback

## Week 6 Assessment

This repository is part of the GitHub Copilot training Week 6 assessment, focusing on:
- Pull request creation and management
- Copilot-assisted PR descriptions
- Code review workflows
- Applying inline review suggestions

## License

MIT License
