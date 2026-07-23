from __future__ import annotations

from collections.abc import Iterator

import serial


class SerialSensor:
    """Read newline-delimited messages from a USB/UART sensor."""

    def __init__(
        self,
        port: str,
        baudrate: int = 9600,
        timeout: float = 1.0,
    ) -> None:
        self.connection = serial.Serial(
            port=port,
            baudrate=baudrate,
            timeout=timeout,
        )

    def read_lines(self) -> Iterator[str]:
        """Yield one decoded sensor message for each newline received."""
        while True:
            message = self.connection.readline()
            if message:
                yield message.decode("utf-8", errors="replace").strip()

    def read_chunks(self, size: int = 64) -> Iterator[bytes]:
        """Yield raw UART bytes, preserving binary radar packets."""
        while True:
            message = self.connection.read(size)
            if message:
                yield message

    def close(self) -> None:
        self.connection.close()

    def __enter__(self) -> SerialSensor:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Print newline-delimited serial sensor data")
    parser.add_argument("port", help="Serial device, for example /dev/ttyUSB0")
    parser.add_argument("--baudrate", type=int, default=9600)
    args = parser.parse_args()

    with SerialSensor(args.port, args.baudrate) as sensor:
        for line in sensor.read_lines():
            print(line, flush=True)