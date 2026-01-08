from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("127.0.0.1", port=1502)
client.connect()

def read_reg(addr):
    res = client.read_holding_registers(addr, count=1)
    if not res or not hasattr(res, "registers") or len(res.registers) == 0:
        return None
    return res.registers[0]

voltage = read_reg(0)
current = read_reg(1)
power   = read_reg(2)

print("Voltage:", voltage)
print("Current:", current)
print("Power  :", power)

client.close()
