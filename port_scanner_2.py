import socket
import threading
from queue import Queue
from datetime import datetime

open_ports = []
lock = threading.Lock()
port_queue = Queue()
log_lines = []

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()

        if result == 0:
            try:
                service = socket.getservbyport(port, "tcp")
            except:
                service = "unknown"
            msg = f"Port {port:<6} --> OPEN     ({service})"
            with lock:
                open_ports.append(port)
                log_lines.append(msg)
            print(msg)
        else:
            msg = f"Port {port:<6} --> CLOSED"
            with lock:
                log_lines.append(msg)

    except socket.timeout:
        msg = f"Port {port:<6} --> TIMEOUT"
        with lock:
            log_lines.append(msg)
    except socket.error as e:
        msg = f"Port {port:<6} --> ERROR ({e})"
        with lock:
            log_lines.append(msg)

def worker(host):
    while not port_queue.empty():
        port = port_queue.get()
        scan_port(host, port)
        port_queue.task_done()

def save_log(host, start_port, end_port):
    filename = f"scan_{host}_{start_port}-{end_port}.log"
    with open(filename, "w") as f:
        f.write(f"TCP Port Scan Results\n")
        f.write(f"Host       : {host}\n")
        f.write(f"Port Range : {start_port} - {end_port}\n")
        f.write(f"Scanned At : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 40 + "\n\n")
        for line in sorted(log_lines):
            f.write(line + "\n")
        f.write("\n" + "=" * 40 + "\n")
        f.write(f"Open Ports : {sorted(open_ports)}\n")
    print(f"\nLog saved --> {filename}")

def run_scanner(host, start_port, end_port):
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        print(f"Error: Could not resolve host '{host}'")
        return

    print(f"\nScanning {host} ({ip}) | Ports: {start_port} - {end_port}\n")

    for port in range(start_port, end_port + 1):
        port_queue.put(port)

    threads = []
    for _ in range(100):
        t = threading.Thread(target=worker, args=(ip,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print("\n--- Scan Complete ---")
    if open_ports:
        print(f"Open Ports : {sorted(open_ports)}")
    else:
        print("No open ports found.")

    save_log(host, start_port, end_port)

host = input("Enter host (e.g. scanme.nmap.org): ")
start = int(input("Start port: "))
end = int(input("End port: "))

run_scanner(host, start, end)
