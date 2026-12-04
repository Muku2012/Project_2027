"""
Keysight 34461A DMM DC Voltage Measurement Interface
Connect via USB using pyvisa, configured for DC voltage measurements
"""
import pyvisa
import serial
import time

#-----------------------------------------------------------------------------------
# Class definition for DMM
#-----------------------------------------------------------------------------------

#rm = pyvisa.Resourcemanager()
#print("Instrument address" : rm.list_resource() )

class Multimeter:
    
    def __init__(self): # contructor for the class DMM
        self.intrument_1 = None
        self.dmm = None

    def port_config(self): # configure the USB port
        
        self.instrument_1 = pyvisa.ResourceManager()
        self.dmm = self.instrument_1.list_resources()
        print(f"The connected instrment is: {self.dmm}")
        self.dmm = self.instrument_1.open_resource("USB0::0x2A8D::0x1401::MY57209830::0::INSTR")
        print(self.dmm.query("*IDN?"))

    def port_close(self): # closing the port

        if self.dmm:
            self.dmm.close()
        if self.instrument_1:
            self.instrument_1.close() 

    def dmm_setup(self): # measurement setup

        self.dmm.write("*CLS")
        self.dmm.write ("*RST") # Reset all the settings
        time.sleep(0.5) # settling time
        self.dmm.write("configure:voltage:DC")
        self.dmm.write("voltage:DC:NPLC 10") #set NPLC = 10
        time.sleep(0.2)
        print(f"NPLC = ,{self.dmm.query("voltage:DC:NPLC?"):.5}")



    def dmm_measurement(self): #method for voltage measurement
       
        self.voltage = float(self.dmm.query("READ?"))
        print(f"DC Voltage = {self.voltage: .5}V")





dmm_1 = Multimeter()
dmm_1.port_config()
dmm_1.dmm_setup()
dmm_1.dmm_measurement()
dmm_1.port_close()










"""

class Family:
    def __init__(self, arg1,arg2,arg3,arg4):
        self.attribute1 = arg1
        self.attribute2 = arg2
        self.attribute3 = arg3
        self.attribute4 = arg4

#method in a class

    def method_exp(self):
        print(f"hehe,{self.attribute1} huhu {self.attribute2}")


#creation of instance otherwise known as instance

object1 = Family(arg1 = "Father", arg2 = "Mother", arg3 = "Son", arg4 = "Daughter")
print(object1.attribute1)
print(object1.attribute2)
print(object1.attribute3)
print(object1.attribute4)

object1.method_exp() """


"""
# function for initializing the DMM

def dmm_init(): 
    rm = pyvisa.ResourceManager()
    resources = rm.list_resources()
    print("The Instrument ID is: ", resources)
    dmm = rm.open_resource("USB0::0x2A8D::0x1401::MY57209830::0::INSTR")
    print(dmm.query("*IDN?"))
    #dmm.close()

# function to close the port

#def dmm_close():
    




# main function for calling all the required functions
def main():
    dmm_init()  
    #dmm_close() 


main()"""