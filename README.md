# Linux Network Health Monitor and Incident Response Lab

A NOC-style monitoring lab built with Ubuntu on WSL, Python, and `tcpdump`. It checks DNS, HTTPS, and a local HTTP service, then records status and response time in a CSV log.

## Problem

A NOC engineer needs to detect when an application is unavailable and determine whether the fault affects one service or the wider network.

## What I built

- A Python monitor that checks DNS resolution for `example.com`.
- An HTTPS check for `https://example.com`.
- An HTTP check for the local test service at `http://127.0.0.1:8000`.
- Timestamped status and latency records in `health-checks.csv`.
- A controlled service outage and recovery exercise.
- A `tcpdump` capture of local HTTP traffic.

## Incident exercise

1. Confirmed DNS and HTTPS were healthy.
2. Started a local Python HTTP server; the monitor reported `LOCAL_HTTP` as `UP`.
3. Stopped the server; the monitor reported `DOWN` with `Connection refused`.
4. Confirmed DNS and HTTPS stayed `UP`, isolating the fault to the local HTTP service.
5. Restarted the server; the monitor reported `UP` with HTTP 200.

## Tools

- Ubuntu on Windows Subsystem for Linux (WSL)
- Python 3 standard library
- `tcpdump`
- `curl`, `ping`, `traceroute`, DNS utilities, and `iperf3`

## Files

- `monitor.py` — periodic health checks
- `health-checks.csv` — timestamped check results
- `incident-report.md` — outage analysis and recovery notes
- `README.md` — project overview and run instructions

## Run the lab

Start the monitor with `python3 monitor.py`.

In another Ubuntu terminal, start the local webpage with `python3 -m http.server 8000 --bind 127.0.0.1`.

To inspect its traffic, use `sudo tcpdump -i lo -nn -A -c 12 'tcp port 8000'`.

Stop the monitor or server with **Ctrl+C**.

## Scope and limits

This is a learning simulation running inside WSL. It demonstrates service checks, response-time logging, packet capture, and fault isolation. It does not monitor physical routers or replace a production monitoring platform.



## Evidence

### Outage and recovery log

![Monitor log showing the service outage and recovery](screenshots/01-outage-recovery-log.png)

### Packet capture

![tcpdump summary of local HTTP traffic](screenshots/02-tcpdump-summary.png)
