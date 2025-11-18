#!/usr/bin/env python3
"""
scan_quick_socket_demo.py

Iterate a list of common ports and attempt TCP connect to the same host
used by `quick_socket_demo.py`. Results are printed and appended to the
log file `lab4_2/lab4-2_activity.log`.
"""
import socket
import time
from datetime import datetime

HOST = "scanme.nmap.org"
PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 587, 3306, 8080, 8443]
TIMEOUT = 3.0
LOGPATH = "lab4_2/lab4-2_activity.log"


def log(msg: str):
    timestamp = datetime.utcnow().isoformat() + "Z"
    line = f"{timestamp} {msg}\n"
    print(line, end="")
    try:
        with open(LOGPATH, "a") as f:
            f.write(line)
    except Exception:
        pass


def try_connect(host: str, port: int, timeout: float = TIMEOUT):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    start = time.monotonic()
    try:
        s.connect((host, port))
        elapsed = time.monotonic() - start
        s.close()
        return ("open", elapsed, None)
    except ConnectionRefusedError as e:
        elapsed = time.monotonic() - start
        return ("refused", elapsed, str(e))
    except socket.timeout:
        elapsed = time.monotonic() - start
        return ("timeout", elapsed, None)
    except socket.error as e:
        elapsed = time.monotonic() - start
        return ("error", elapsed, str(e))


def main():
    log(f"Starting scan host={HOST} ports={PORTS}")
    for port in PORTS:
        status, elapsed, info = try_connect(HOST, port)
        if status == "open":
            log(f"{HOST}:{port} -> OPEN (elapsed={elapsed:.3f}s)")
        elif status == "refused":
            log(f"{HOST}:{port} -> ConnectionRefusedError (elapsed={elapsed:.3f}s) {info}")
        elif status == "timeout":
            log(f"{HOST}:{port} -> TIMEOUT (elapsed={elapsed:.3f}s)")
        else:
            log(f"{HOST}:{port} -> SOCKET_ERROR (elapsed={elapsed:.3f}s) {info}")


if __name__ == "__main__":
    main()
