from pymodbus.server import StartTcpServer
from pymodbus.datastore import (
    ModbusSlaveContext,
    ModbusServerContext,
    ModbusSequentialDataBlock
)

# INIT EMPTY BLOCK
store = ModbusSlaveContext(
    hr=ModbusSequentialDataBlock(0, [0]*10)
)

context = ModbusServerContext(slaves=store, single=True)

# 🔥 SET VALUE EXPLICIT (INI KUNCI)
context[0x00].setValues(3, 0, [220, 10, 1500])

print("Modbus TCP Server running on port 1502...")
StartTcpServer(context, address=("0.0.0.0", 1502))
