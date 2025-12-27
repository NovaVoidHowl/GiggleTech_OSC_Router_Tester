# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-12-27

### Added

- Initial release of GiggleTech OSC Router Tester
- OSC test client for validating GiggleTech OSC Router and hardware stack
- Continuous triangular wave ramping (0.0 → 1.0 → 0.0) for proximity values
- Real-time visual progress bar in terminal
- Command-line interface with configurable options:
  - Target IP address and port
  - Proximity parameter name
  - Ramp duration and update rate
- Automatic virtual environment management via `run_test.sh`
- Clean shutdown with motor stop signal (sends 0.0 on exit)
- Comprehensive documentation:
  - README.md with reference-style shields
  - QUICKSTART.md for quick reference
  - CONTRIBUTING.md with pre-commit guidelines
  - Copilot instructions for AI coding agents
- Development tooling:
  - Pre-commit hooks (JSON, YAML, Markdown formatting, flake8)
  - EditorConfig for consistent formatting
  - Python code formatting with 2-space indentation
  - Flake8 and Pylint configuration
  - Multiple linting configurations (.yamllint, .markdownlint)
- Example usage patterns and troubleshooting guide
- Support for custom waveform patterns (sine, square, sawtooth)

### Technical Details

- Python 3.6+ compatible
- Uses `pythonosc` library for OSC communication
- Single-threaded synchronous design
- Default settings: localhost:9001, 50Hz update rate, 2s ramp duration

[1.0.0]: https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/releases/tag/v1.0.0
