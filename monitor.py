import csv
import socket
import time
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen

LOG_FILE = Path("health-checks.csv")
INTERVAL_SECONDS = 5
HTTP_TIMEOUT_SECONDS = 5


def check_dns():
    answers = socket.getaddrinfo(
        "example.com",
        443,
        type=socket.SOCK_STREAM,
    )
    addresses = sorted({answer[4][0] for answer in answers})
    return f"resolved to {', '.join(addresses)}"


def check_http(url):
    with urlopen(url, timeout=HTTP_TIMEOUT_SECONDS) as response:
        response.read(1)
        return f"HTTP {response.status}"


CHECKS = [
    ("DNS", "example.com", check_dns),
    ("HTTPS", "https://example.com", lambda: check_http("https://example.com")),
    ("LOCAL_HTTP", "http://127.0.0.1:8000", lambda: check_http("http://127.0.0.1:8000")),
]


def save_result(timestamp, name, target, status, latency_ms, details):
    first_write = not LOG_FILE.exists()

    with LOG_FILE.open("a", newline="", encoding="utf-8") as log_file:
        writer = csv.writer(log_file)

        if first_write:
            writer.writerow(
                ["timestamp", "check", "target", "status", "latency_ms", "details"]
            )

        writer.writerow([timestamp, name, target, status, latency_ms, details])


def main():
    print("Network Operations Lab monitor running. Press Ctrl+C to stop.")

    try:
        while True:
            cycle_started = time.monotonic()

            for name, target, check in CHECKS:
                check_started = time.monotonic()

                try:
                    details = check()
                    status = "UP"
                except Exception as error:
                    details = f"{type(error).__name__}: {error}"
                    status = "DOWN"

                latency_ms = round((time.monotonic() - check_started) * 1000, 2)
                timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
                details = " ".join(details.split())

                print(
                    f"{timestamp} | {name:<9} | {status:<4} | "
                    f"{latency_ms:>7} ms | {details}",
                    flush=True,
                )
                save_result(timestamp, name, target, status, latency_ms, details)

            elapsed = time.monotonic() - cycle_started
            time.sleep(max(0, INTERVAL_SECONDS - elapsed))

    except KeyboardInterrupt:
        print(f"\nMonitor stopped. Results are in {LOG_FILE.resolve()}")


if __name__ == "__main__":
    main()
