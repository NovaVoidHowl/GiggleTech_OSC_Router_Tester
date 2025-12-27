<a name="readme-top"></a>

<!-- PROJECT SHIELDS -->

<!--
*** I'm using markdown "reference style" links for readability.
*** Reference links are enclosed in brackets [ ] instead of parentheses ( ).
*** See the bottom of this document for the declaration of the reference variables
*** for contributors-url, forks-url, etc. This is an optional, concise syntax you may use.
*** https://www.markdownguide.org/basic-syntax/#reference-style-links
-->

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![License][license-shield]][license-url]

<!-- PROJECT LOGO -->

<br />
<div align="center">

<h3 align="center">GiggleTech OSC Router Tester</h3>

<p align="center">
    A simple test application for validating the GiggleTech OSC Router and hardware stack
    <br />
    <a href="https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/blob/main/README.md">
    <strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/issues">Report Bug</a>
    ·
    <a href="https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/issues">Request Feature</a>
  </p>
</div>

<!-- TABLE OF CONTENTS -->

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about">About</a>
      <ul>
        <li><a href="#features">Features</a></li>
      </ul>
    </li>
    <li>
      <a href="#installation">Installation</a>
      <ul>
        <li><a href="#quick-install-recommended">Quick Install (Recommended)</a></li>
        <li><a href="#manual-installation">Manual Installation</a></li>
      </ul>
    </li>
    <li>
      <a href="#usage">Usage</a>
      <ul>
        <li><a href="#basic-test-localhost">Basic Test (localhost)</a></li>
        <li><a href="#test-specific-device">Test Specific Device</a></li>
        <li><a href="#command-line-options">Command Line Options</a></li>
      </ul>
    </li>
    <li><a href="#testing-workflow">Testing Workflow</a></li>
    <li><a href="#troubleshooting">Troubleshooting</a></li>
    <li><a href="#advanced-usage">Advanced Usage</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#project-tools">Project Tools</a></li>
  </ol>
</details>

<!-- ABOUT -->

## About

This tool sends continuous ramping proximity values over OSC to test motor control and ensure everything is working
correctly with the GiggleTech OSC Router and hardware stack.

> [!NOTE]
> This is a testing tool designed to validate OSC communication and hardware functionality.

### Features

- 🔄 Continuous triangular ramp (0.0 → 1.0 → 0.0) proximity values
- 📊 Real-time visual progress bar
- ⚙️ Configurable target IP, port, and parameters
- 🎛️ Adjustable ramp speed and update rate
- 🛑 Clean shutdown with motor stop (sends 0.0 on exit)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- INSTALLATION -->

## Installation

### Quick Install (Recommended)

The `run_test.sh` script automatically creates a virtual environment and installs dependencies:

```bash
./run_test.sh
```

### Manual Installation

> [!TIP]
> It's recommended to use a virtual environment to avoid contaminating your system Python installation.

1. Install Python 3.6 or higher

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Linux/Mac
   # or
   venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   Or install directly:

   ```bash
   pip install python-osc
   ```

4. When you're done, deactivate the virtual environment:

   ```bash
   deactivate
   ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- USAGE -->

## Usage

### Basic Test (localhost)

Test the default device on localhost:

```bash
# If using run_test.sh (recommended):
./run_test.sh

# Or if using venv manually:
source venv/bin/activate
python giggletech_tester.py
```

### Test Specific Device

Test a specific GiggleTech OSC Router instance on your network:

```bash
# Using run_test.sh:
./run_test.sh --ip 192.168.1.100 --parameter proximity_02

# Or with venv manually:
source venv/bin/activate
python giggletech_tester.py --ip 192.168.1.100 --parameter proximity_02
```

### Adjust Ramp Speed

Faster ramping (1 second per cycle):

```bash
./run_test.sh --duration 1.0
```

Slower ramping (4 seconds per cycle):

```bash
./run_test.sh --duration 4.0
```

### Higher Update Rate

For smoother ramping (100 Hz):

```bash
./run_test.sh --rate 100
```

### Command Line Options

```text
--ip IP              Target IP address (default: 127.0.0.1)
--port PORT          Target OSC port (default: 9001)
--parameter PARAM    Proximity parameter name (default: proximity_01)
--duration SECONDS   Ramp cycle duration in seconds (default: 2.0)
--rate HZ            Update rate in Hz (default: 50)
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- TESTING WORKFLOW -->

## Testing Workflow

1. **Start the GiggleTech OSC Router**

   - Make sure your `config.yml` is properly configured
   - Run the router application

2. **Run the tester**

   ```bash
   ./run_test.sh
   ```

3. **Observe the behavior**

   - The motor should smoothly ramp up and down
   - Watch the console output on both the tester and router
   - Verify the hardware responds correctly

4. **Stop the test**

   - Press `Ctrl+C`
   - The tester will send a 0.0 value to stop the motor
   - Verify the motor stops cleanly

### What to Look For

✅ **Working correctly:**

- Smooth ramping of motor speed
- No connection errors in router logs
- Hardware responds to the full range (0.0 to 1.0)
- Clean stop when test ends

❌ **Issues:**

- Router not receiving messages (check IP/port)
- Jerky or inconsistent motor movement (check update rate)
- Motor doesn't stop (check terminator functionality)
- Connection timeouts (check network/firewall)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- TROUBLESHOOTING -->

## Troubleshooting

**Router not receiving messages:**

- Verify the router is running and listening on the correct port
- Check the IP address (use `127.0.0.1` for localhost)
- Ensure firewall allows OSC traffic

**Motor behavior issues:**

- Check the `config.yml` settings (min_speed, max_speed, etc.)
- Verify the proximity parameter name matches the configuration
- Review router logs for processing errors

**Network issues:**

- Ensure tester and router are on the same network/can route to one and other
- Test with localhost first, then move to network testing
- Check for OSC port conflicts

### Example Output

```text
Starting GiggleTech OSC Tester
Target: 127.0.0.1: 9001
OSC Address: /avatar/parameters/proximity_01
Ramp Duration: 2.0s
Update Rate: 50.0 Hz
--------------------------------------------------
Press Ctrl+C to stop

Proximity: 0.573 |███████████████████████░░░░░░░░░░░░░░░░░|
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ADVANCED USAGE -->

## Advanced Usage

### Test Multiple Devices Sequentially

Create a bash script to test multiple devices:

```bash
#!/bin/bash
echo "Testing Device 1..."
./run_test.sh --parameter proximity_01 &
PID1=$!
sleep 10
kill $PID1

echo "Testing Device 2..."
./run_test.sh --parameter proximity_02 &
PID2=$!
sleep 10
kill $PID2
```

### Custom Test Patterns

Modify the `giggletech_tester.py` script to create custom patterns:

- **Sine wave**: Add `import math` then use:

  ```python
  proximity_value = (math.sin(elapsed * 2 * math.pi / self.ramp_duration) + 1) / 2
  ```

- **Square wave**:

  ```python
  proximity_value = 1.0 if (elapsed % self.ramp_duration) < (self.ramp_duration / 2) else 0.0
  ```

- **Sawtooth**:

  ```python
  proximity_value = (elapsed % self.ramp_duration) / self.ramp_duration
  ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTRIBUTING -->

## Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create.
Any contributions you make are **appreciated**.

If you have a suggestion that would make this better, please fork the repo and create a pull request.
You can also simply open an issue with the tag "enhancement".

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- LICENSE -->

## License

Please see [LICENSE](LICENSE) for information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTACT -->

## Contact

[@NovaVoidHowl](https://novavoidhowl.uk/)

Project Link: [https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester](https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- PROJECT TOOLS -->

## Project Tools

- VS Code, IDE
- Pre-Commit, linting and error detection
- GitHub Copilot, code error/issue analysis

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->

<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->

[contributors-shield]: https://img.shields.io/github/contributors/NovaVoidHowl/GiggleTech_OSC_Router_Tester.svg?style=plastic
[contributors-url]: https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/NovaVoidHowl/GiggleTech_OSC_Router_Tester.svg?style=plastic
[forks-url]: https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/network/members
[issues-shield]: https://img.shields.io/github/issues/NovaVoidHowl/GiggleTech_OSC_Router_Tester.svg?style=plastic
[issues-url]: https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/issues
[license-shield]: https://img.shields.io/github/license/NovaVoidHowl/GiggleTech_OSC_Router_Tester.svg?style=plastic
[license-url]: https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/blob/main/LICENSE
[stars-shield]: https://img.shields.io/github/stars/NovaVoidHowl/GiggleTech_OSC_Router_Tester.svg?style=plastic
[stars-url]: https://github.com/NovaVoidHowl/GiggleTech_OSC_Router_Tester/stargazers
