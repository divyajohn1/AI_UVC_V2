# Raspberry Pi serial sensor setup

The reader in `app/sensors/serial_sensor.py` expects the sensor to send one
message followed by a newline (`\n`) over USB serial or UART.

## Install pyserial

From the project directory on the Raspberry Pi:

```bash
cd ~/AI_UVC_V2
sudo apt update
sudo apt install -y python3-venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Using `python -m pip` after activating `.venv` ensures that pyserial is
installed into the same Python environment that runs the application. This
also avoids the `externally-managed-environment` error from Raspberry Pi OS.

## Find the serial port

Connect the sensor and run:

```bash
ls /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
dmesg --follow
```

Common USB sensor ports are `/dev/ttyUSB0` and `/dev/ttyACM0`. If access is
denied, add the user running the program to the serial-device group and log
in again:

```bash
sudo usermod -a -G dialout "$USER"
```

For a GPIO UART sensor, use the port enabled by the Raspberry Pi UART
configuration, commonly `/dev/serial0`. The sensor's TX must connect to the
Pi's RX, the sensor's RX to the Pi's TX, and both devices must share GND.
Never connect a 5 V signal directly to a Raspberry Pi GPIO pin.

## Test the sensor reader

Replace the port and baud rate with the values from the sensor datasheet:

```bash
source .venv/bin/activate
python -m app.sensors.serial_sensor /dev/ttyUSB0 --baudrate 9600
```

You should see one line for each message received. The baud rate, data bits,
parity, stop bits, and message format must match the sensor configuration.

## Use it from the application

```python
from app.sensors.serial_sensor import SerialSensor

with SerialSensor("/dev/ttyUSB0", baudrate=9600) as sensor:
    for message in sensor.read_lines():
        print(f"Sensor: {message}")
        # Parse `message` here according to the sensor protocol.
```

Run that code from the repository root so `app` is importable. If the sensor
sends JSON, for example `{"temperature": 23.4}`, parse it with Python's
`json.loads` rather than splitting the text manually.