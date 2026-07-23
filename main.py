import argparse
from datetime import datetime, timezone

from app.controller.state_machine import StateMachine
from app.sensors.serial_sensor import SerialSensor


def run_uvc_disinfection_system():
    machine = StateMachine(countdown_duration=3)
    machine.run_cycle()


def main():
    parser = argparse.ArgumentParser(description="Read radar data for the UVC system")
    parser.add_argument("port", help="Serial device, for example /dev/ttyUSB0")
    parser.add_argument("--baudrate", type=int, default=9600)
    parser.add_argument(
        "--text",
        action="store_true",
        help="Decode input as newline-delimited text instead of binary hex",
    )
    parser.add_argument("--chunk-size", type=int, default=64)
    parser.add_argument(
        "--log-file",
        default="radar_data.log",
        help="Append live radar data to this file (default: radar_data.log)",
    )
    args = parser.parse_args()

    try:
        with (
            SerialSensor(args.port, baudrate=args.baudrate) as sensor,
            open(args.log_file, "a", buffering=1, encoding="utf-8") as log_file,
        ):
            if args.text:
                for message in sensor.read_lines():
                    timestamp = datetime.now(timezone.utc).isoformat()
                    output = f"{timestamp} Sensor: {message}"
                    print(output, flush=True)
                    log_file.write(output + "\n")
            else:
                for message in sensor.read_chunks(args.chunk_size):
                    timestamp = datetime.now(timezone.utc).isoformat()
                    output = f"{timestamp} Radar: {message.hex(' ')}"
                    print(output, flush=True)
                    log_file.write(output + "\n")
    except KeyboardInterrupt:
        print("\nStopped reading sensor data")


if __name__ == "__main__":
    main()
