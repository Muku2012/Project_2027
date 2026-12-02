"""
Keysight 34461A DMM DC Voltage Measurement Interface
Connect via USB using pyvisa, configured for DC voltage measurements
"""
import pyvisa
import time

dmm_rm = pyvisa.ResourceManager()
dmm = dmm_rm.list_resources()
print(dmm)

dmm = dmm_rm.open_resource("USB0::0x2A8D::0x1401::MY57209830::0::INSTR")

print(dmm.query("*IDN?"))

dmm.write("configure:current:DC 10")

current_reading = float(dmm.query("READ?"))
print("Current Reading:", current_reading)

print(dmm.query("measure:voltage:DC?"))
print(dmm.query("measure:current:DC? 10"))
#dmm.close()
dmm.write("*CLS")
dmm.write("system:Local")
dmm.close()