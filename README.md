# 🔍 TCP Port Scanner

A multi-threaded TCP Port Scanner built in Python as part of the **SyntecxHub Cybersecurity Internship Program**.

## 📌 Features

- Scan a single host or a range of ports
- Multi-threaded scanning for fast results
- Detects Open, Closed, and Timeout ports
- Shows service name for open ports (e.g. HTTP, SSH)
- Saves scan results to a `.log` file automatically
- Handles all socket exceptions properly

## 🛠️ Technologies Used

- Python 3
- `socket` — TCP connection
- `threading` — concurrent scanning
- `queue` — thread-safe port management

## 🚀 How to Run

```bash
python port_scanner.py
```

Then enter when prompted:
```
Enter host (e.g. scanme.nmap.org): scanme.nmap.org
Start port: 1
End port: 1000
```

## 📄 Output Example

```
Scanning scanme.nmap.org (45.33.32.156) | Ports: 1 - 1000

Port 22     --> OPEN     (ssh)
Port 80     --> OPEN     (http)

--- Scan Complete ---
Open Ports : [22, 80]

Log saved --> scan_scanme.nmap.org_1-1000.log
```

## 📁 Files

| File | Description |
|------|-------------|
| `port_scanner.py` | Main scanner script |
| `scan_*.log` | Auto-generated scan result log |

## ⚠️ Disclaimer

This tool is for **educational purposes only**.
Only scan hosts you have permission to scan.

---

**Internship:** SyntecxHub Cybersecurity Internship  
**Project:** Week 1 — Project 1
