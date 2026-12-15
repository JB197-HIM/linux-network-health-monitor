# Incident Report: Local HTTP Service Outage

## Summary

During a controlled lab exercise, the local HTTP service at `127.0.0.1:8000` became unavailable. The monitor detected the failure while DNS and external HTTPS checks remained healthy.

## Detection

The monitor logged `LOCAL_HTTP` as `DOWN` with `Connection refused`. The CSV log contains several consecutive failed checks during the outage.

At the same time, DNS resolution for `example.com` remained `UP`, and HTTPS requests to `https://example.com` continued to return HTTP 200. This helped distinguish a local service failure from a wider connectivity or DNS problem.

## Root cause

The local Python HTTP server process was stopped during the test. The connection was refused because nothing was listening on port 8000.

## Resolution

The HTTP server was restarted with `python3 -m http.server 8000 --bind 127.0.0.1`. The monitor then recorded the local HTTP check as `UP` with HTTP 200.

## Packet evidence

While the local server was running, `sudo tcpdump -i lo -nn -A -c 12 'tcp port 8000'` captured 12 packets and reported 0 dropped. The capture showed the local HTTP request and response.

A later capture after the server was stopped saw no packets, which was expected because no HTTP traffic was being generated.

## Outcome

The lab demonstrated how repeated health checks, timestamps, response details, and packet capture can help identify and verify a service outage.
