# GiggleTech OSC Router Tester - AI Coding Agent Instructions

## Project Overview
Simple Python-based OSC test client for validating the GiggleTech OSC Router and hardware stack. Sends continuous ramping proximity values (triangular wave 0.0 → 1.0 → 0.0) to simulate motor control and verify end-to-end functionality.

## Architecture

### Component Structure
- **giggletech_tester.py**: Main Python application
  - `GiggleTechTester` class manages OSC client and ramping logic
  - Uses `pythonosc` library for OSC communication
  - Single-threaded with time-based loop for value generation
- **run_test.sh**: Bash launcher script
  - Auto-creates Python virtual environment
  - Manages dependency installation
  - Passes command-line arguments through to Python script
- **Configuration Files**:
  - `setup.cfg`: autopep8/pycodestyle/flake8 configuration
  - `.editorconfig`: Cross-editor formatting rules
  - `.pre-commit-config.yaml`: Pre-commit hooks for code quality
  - `.flake8`: Flake8 linter configuration
  - `.pylintrc`: Pylint configuration
  - `.gitignore`: Git ignore patterns (excludes venv)
  - `.yamllint.yaml`: YAML linting rules
  - `.markdownlint.yaml`: Markdown linting configuration
  - `.mdformat.toml`: Markdown formatting configuration
- **Documentation**:
  - `README.md`: Main project documentation with reference-style shields
  - `QUICKSTART.md`: Quick reference guide
  - `CONTRIBUTING.md`: Contributing guidelines and pre-commit setup
  - `LICENSE`: Project license file
  - `.github/copilot-instructions.md`: AI coding agent instructions

### Key Data Flow
1. User starts tester via `run_test.sh` or direct Python invocation
2. Tester creates OSC UDP client targeting router IP:port
3. Infinite loop calculates triangular wave value based on elapsed time
4. OSC message sent to `/avatar/parameters/{parameter}` with float value
5. Visual progress bar displayed in terminal
6. On Ctrl+C, sends 0.0 to stop motor and exits cleanly

## Critical Patterns

### OSC Message Format
```python
# Target address format matches VRChat avatar parameters
self.osc_address = f"/avatar/parameters/{parameter}"  # e.g., "/avatar/parameters/proximity_01"

# Send float value between 0.0 and 1.0
self.client.send_message(self.osc_address, proximity_value)
```

### Triangular Wave Generation
```python
# Calculate position in ramp cycle (0.0 to 1.0)
cycle_position = (elapsed % self.ramp_duration) / self.ramp_duration

# Create triangle wave (ramp up then down)
if cycle_position < 0.5:
  proximity_value = cycle_position * 2.0  # Ramp up: 0.0 → 1.0
else:
  proximity_value = 2.0 - (cycle_position * 2.0)  # Ramp down: 1.0 → 0.0
```

### Virtual Environment Management
```bash
# run_test.sh pattern
VENV_DIR="venv"
if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
fi
source "$VENV_DIR/bin/activate"
# ... install deps, run script ...
deactivate
```

## Development Workflows

### Running the Tester
```bash
# Quick start (recommended - handles venv automatically)
./run_test.sh

# With options
./run_test.sh --ip 192.168.1.100 --parameter proximity_02 --duration 3.0 --rate 100

# Manual (with venv)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python giggletech_tester.py
deactivate
```

### Testing Against Router
1. Start GiggleTech OSC Router with configured devices
2. Verify router is listening on port 9001 (or configured port)
3. Run tester pointing to router IP
4. Observe:
   - Router console shows proximity values and motor commands
   - Hardware responds with motor ramping
   - Clean motor stop on Ctrl+C

### Modifying Waveforms
Custom patterns can be added by modifying the wave generation logic in `start()`:
- **Sine wave**: Import `math`, use `(math.sin(elapsed * 2 * math.pi / self.ramp_duration) + 1) / 2`
- **Square wave**: `1.0 if (elapsed % self.ramp_duration) < (self.ramp_duration / 2) else 0.0`
- **Sawtooth**: `(elapsed % self.ramp_duration) / self.ramp_duration`

## Project-Specific Conventions

### README.md Style
The README follows a reference-style shields pattern:
- Top section includes GitHub shields (contributors, forks, stars, issues, license)
- Reference-style links defined at bottom of file
- Centered project title and description
- Collapsible table of contents
- Sections marked with HTML comments (`<!-- SECTION -->`)
- "Back to top" links at end of each major section
- Uses callout blocks: `> [!NOTE]`, `> [!TIP]`, etc.

### Code Formatting
- **Indentation**: 2 spaces (non-standard for Python, configured in setup.cfg)
- **Line length**: 120 characters max
- **Continuation indents**: 2 spaces (configured via `continuation_indent_width`)
- **Formatter**: autopep8 with custom args in VS Code settings

### Python Style (setup.cfg)
```ini
[pycodestyle]
indent_size = 2
continuation_indent_width = 2

[flake8]
indent_size = 2
max-line-length = 120
continuation_indent_width = 2
```

### Documentation Pattern
Every class and function has docstrings:
```python
class GiggleTechTester:
  """
  Brief one-line summary.
  
  Extended description explaining purpose, behavior,
  and integration points.
  """
  
  def method(self, arg):
    """Brief description of method."""
```

### Progress Display Pattern
```python
def _display_progress(self, value):
  """Display a visual progress bar of the current proximity value."""
  bar_length = 40
  filled_length = int(bar_length * value)
  bar_segment = '█' * filled_length + '░' * (bar_length - filled_length)
  print(f"\rProximity: {value: .3f} |{bar_segment}| ", end='', flush=True)
```
Uses `\r` for in-place terminal updates. Private method convention with `_` prefix.

## Configuration

### Command-Line Arguments
```python
parser.add_argument('--ip', type=str, default='127.0.0.1',
                    help='Target IP address (default: 127.0.0.1)')
parser.add_argument('--port', type=int, default=9001,
                    help='Target OSC port (default: 9001)')
parser.add_argument('--parameter', type=str, default='proximity_01',
                    help='Proximity parameter name (default: proximity_01)')
parser.add_argument('--duration', type=float, default=2.0,
                    help='Ramp cycle duration in seconds (default: 2.0)')
parser.add_argument('--rate', type=int, default=50,
                    help='Update rate in Hz (default: 50)')
```

### Default Values Rationale
- **Port 9001**: Standard GiggleTech router receive port
- **localhost**: Safe default for local testing
- **proximity_01**: Matches first device in router config examples
- **2.0s ramp**: Visible but not too slow for quick testing
- **50 Hz**: Smooth motor control without excessive network traffic

## External Integration Points

### GiggleTech OSC Router
- Expects OSC messages on UDP port (default 9001)
- Address format: `/avatar/parameters/{proximity_parameter}`
- Float values: 0.0 (off) to 1.0 (full speed)
- Router processes values into motor commands for hardware

### pythonosc Library
- `udp_client.SimpleUDPClient(ip, port)`: Create OSC sender
- `client.send_message(address, value)`: Send OSC message
- Fire-and-forget UDP (no response expected)
- Accessing `_address` and `_port` for display (protected members)

### Terminal Output
- ANSI escape codes for progress bar (`\r` carriage return)
- Unicode block characters: `█` (filled), `░` (empty)
- Requires terminal with UTF-8 support

## Testing & Debugging

### Verification Checklist
1. **Router receives messages**: Check router console for proximity values
2. **Motor responds**: Hardware should show smooth ramping behavior
3. **Full range**: Verify motor reaches min and max speeds
4. **Clean stop**: Motor stops when test exits (0.0 value sent)
5. **No errors**: No connection timeouts or OSC errors

### Network Troubleshooting
```bash
# Test router is listening
netstat -an | grep 9001

# Test network connectivity
ping 192.168.1.100

# Check firewall allows UDP 9001
# Linux: sudo ufw allow 9001/udp
```

### Common Issues
1. **Router not receiving**: Check IP address, port number, firewall
2. **Motor jerky**: Increase update rate (`--rate 100`)
3. **Motor doesn't stop**: Verify 0.0 sent on exit (KeyboardInterrupt handler)
4. **Progress bar garbled**: Terminal UTF-8 encoding issue

## Pre-commit Hooks

### Configured Hooks
- **pretty-format-json**: Auto-format JSON with 2-space indent
- **check-yaml**: Validate YAML syntax
- **end-of-file-fixer**: Ensure newline at EOF
- **trailing-whitespace**: Remove trailing spaces
- **check-toml**: Validate TOML syntax
- **mdformat**: Format Markdown (with GFM and frontmatter support)
- **pretty-format-yaml**: Format YAML with 120 char line width
- **flake8**: Python linting

### Running Hooks
```bash
# Install hooks
pre-commit install

# Run on all files
pre-commit run --all-files

# Run on staged files (automatic on commit)
git commit
```

## Common Pitfalls

1. **Don't use 4-space indent** - This project uses 2 spaces for Python (configured)
2. **Virtual environment required** - Don't install pythonosc globally, use venv (excluded via .gitignore)
3. **Format output has space** - `Target: IP: PORT` (note space after first colon)
4. **Progress bar requires flush** - Use `flush=True` in print for real-time updates
5. **Ctrl+C handling** - Must catch KeyboardInterrupt to send 0.0 stop signal
6. **Protected member access** - `_address` and `_port` usage is intentional for display
7. **Update interval precision** - Uses `time.sleep()`, not perfectly accurate for high rates
8. **No async/await** - Simple synchronous script, not async despite OSC lib support
9. **Pre-commit required** - Run `pre-commit install` and validate changes before committing (see CONTRIBUTING.md)
10. **IDE files** - Only VSCode/VSCodium and Visual Studio IDE files allowed in repo

## Contributing Workflow

### Setup
1. Clone repository
2. Install pre-commit: `pip install pre-commit`
3. Enable hooks: `pre-commit install`
4. Create virtual environment: `python3 -m venv venv`
5. Activate venv and install dependencies

### Making Changes
1. Fork the project
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Make changes following 2-space indentation
4. Run pre-commit on all files: `pre-commit run --all-files`
5. Commit changes (`git commit -m 'Add some AmazingFeature'`)
6. Push to branch (`git push origin feature/AmazingFeature`)
7. Open Pull Request

See [CONTRIBUTING.md](../CONTRIBUTING.md) for full guidelines.

## Future Enhancement Ideas

- Multi-device sequential testing (test multiple devices in one run)
- Waveform selection via CLI (`--waveform sine|triangle|square|sawtooth`)
- Test duration limit (`--test-duration 30` for automated testing)
- Connection status monitoring (detect if router stops responding)
- Data logging (save sent values and timestamps to CSV)
- Interactive mode (manual slider control instead of auto-ramp)
