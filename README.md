# Modbus TCP Monitoring (Python)

Simple Modbus TCP Server & Client using Python (pymodbus).
Project ini dibuat untuk:
- Belajar Modbus TCP/IP
- Simulasi PLC / Power Meter
- Monitoring data (Voltage, Current, Power)

## Features
- Modbus TCP Server (simulasi device)
- Modbus TCP Client (read holding registers)
- Compatible with old pymodbus versions

## Data Mapping
| Register | Description |
|--------|-------------|
| 0 | Voltage |
| 1 | Current |
| 2 | Power |

## How to Run

### 1. Install dependencies
```bash
pip install pymodbus
