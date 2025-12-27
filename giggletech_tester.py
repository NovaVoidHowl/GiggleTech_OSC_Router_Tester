#!/usr/bin/env python3
"""
GiggleTech OSC Router Tester

A simple test application that sends continuous ramping proximity values
to test the GiggleTech OSC Router and verify the full hardware stack.

Usage:
    python giggletech_tester.py [--port PORT] [--ip IP] [--parameter PARAM]

    Press Ctrl+C to stop the test.
"""

import argparse
import time
from pythonosc import udp_client


class GiggleTechTester:
  """
  OSC test client that sends continuous ramping proximity values.

  This class creates a simple test harness for the GiggleTech OSC Router,
  sending triangular wave patterns (0.0 → 1.0 → 0.0) to simulate motor control
  and verify the full hardware stack is functioning correctly.
  """

  def __init__(self, ip="127.0.0.1", port=9001, parameter="proximity_01",
               ramp_duration=2.0, update_rate=50):
    """
    Initialize the GiggleTech OSC tester.

    Args:
        ip: Target IP address (default: localhost)
        port: Target OSC port (default: 9001)
        parameter: Proximity parameter name (default: proximity_01)
        ramp_duration: Time in seconds for one complete ramp cycle (default: 2.0)
        update_rate: Updates per second (default: 50 Hz)
    """
    self.client = udp_client.SimpleUDPClient(ip, port)
    self.osc_address = f"/avatar/parameters/{parameter}"
    self.ramp_duration = ramp_duration
    self.update_interval = 1.0 / update_rate
    self.running = False

  def start(self):
    """Start the ramping test."""
    self.running = True
    print("Starting GiggleTech OSC Tester")
    print(f"Target: {self.client._address}: {self.client._port}")
    print(f"OSC Address: {self.osc_address}")
    print(f"Ramp Duration: {self.ramp_duration}s")
    print(f"Update Rate: {1 / self.update_interval: .1f} Hz")
    print("-" * 50)
    print("Press Ctrl+C to stop\n")

    start_time = time.time()

    try:
      while self.running:
        # Calculate elapsed time
        elapsed = time.time() - start_time

        # Calculate position in the ramp cycle (0.0 to 1.0)
        cycle_position = (elapsed % self.ramp_duration) / self.ramp_duration

        # Create a triangle wave (ramp up then down)
        if cycle_position < 0.5:
          # Ramp up (0.0 to 1.0)
          proximity_value = cycle_position * 2.0
        else:
          # Ramp down (1.0 to 0.0)
          proximity_value = 2.0 - (cycle_position * 2.0)

        # Send OSC message
        self.client.send_message(self.osc_address, proximity_value)

        # Display progress bar
        self._display_progress(proximity_value)

        # Wait for next update
        time.sleep(self.update_interval)

    except KeyboardInterrupt:
      print("\n\nStopping test...")
      self.stop()

  def stop(self):
    """Stop the test and send zero value."""
    self.running = False
    # Send zero to stop the motor
    self.client.send_message(self.osc_address, 0.0)
    print("Test stopped. Motor should be off.")

  def _display_progress(self, value):
    """Display a visual progress bar of the current proximity value."""
    bar_length = 40
    filled_length = int(bar_length * value)
    bar_segment = '█' * filled_length + '░' * (bar_length - filled_length)
    print(f"\rProximity: {value: .3f} |{bar_segment}| ", end='', flush=True)


def main():
  """Parse command line arguments and run the GiggleTech OSC tester."""
  parser = argparse.ArgumentParser(
      description='GiggleTech OSC Router Tester - Sends ramping proximity values for testing',
      formatter_class=argparse.RawDescriptionHelpFormatter,
      epilog="""
Examples:
  Test default device:
    python giggletech_tester.py

  Test specific device on network:
    python giggletech_tester.py --ip 192.168.1.100 --parameter proximity_02

  Faster ramping:
    python giggletech_tester.py --duration 1.0

  Slower, smoother ramping:
    python giggletech_tester.py --duration 4.0 --rate 100
        """
  )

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

  args = parser.parse_args()

  # Create and start the tester
  tester = GiggleTechTester(
      ip=args.ip,
      port=args.port,
      parameter=args.parameter,
      ramp_duration=args.duration,
      update_rate=args.rate
  )

  tester.start()


if __name__ == '__main__':
  main()
