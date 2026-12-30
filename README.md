# Wayline

A Windows desktop application for GPS location simulation and
route playback on iOS devices over USB.

![Wayline CI](https://github.com/dillanharia/wayline/actions/workflows/ci.yml/badge.svg)

## Overview

Wayline is a personal software engineering project exploring
geospatial algorithms, device communication and desktop application
development.

The application is currently in early development.

## Planned Features

- Interactive map and location search
- USB-connected iOS device management
- GPS location simulation
- Road-based route generation
- Configurable movement speed
- Route playback and simulation controls

## Development Requirements

- Windows 10 or 11
- Python 3.12
- Git

## Getting Started

### Clone the repository

```bash
git clone https://github.com/dillanharia/wayline.git
cd wayline
```

### Create a virtual environment

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### Install development dependencies

```cmd
python -m pip install -e ".[dev]"
```

## Testing

Run the automated test suite:

```cmd
python -m pytest
```

## Code Quality

Run linting checks:

```cmd
python -m ruff check .
```

Verify formatting:

```cmd
python -m ruff format --check .
```

## Continuous Integration

GitHub Actions runs automated tests, linting and formatting
checks on Windows for every push and pull request targeting main.