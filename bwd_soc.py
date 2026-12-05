import time
from mojo import context
#from samsung_mdc import MDC
import asyncio

context.log.level = "INFO"
context.log.info('commandCenter.py')
context.log.info('3x4 video wall with 12 decoders and 12 encoders')
context.log.level = "INFO"

dvTP = context.devices.get('AMX-11002')

# if context.devices.has('Decoder01'):
decD01  = context.devices.get('decD01')

# if context.devices.has('Decoder02'):
decD02 = context.devices.get('Decoder02')

# if context.devices.has('Decoder03'):
decD03 = context.devices.get('Decoder03')

# if context.devices.has('Decoder04'):
decD04 = context.devices.get('Decoder04')

# if context.devices.has('Decoder05'):
decD05 = context.devices.get('Decoder05')

# if context.devices.has('Decoder06'):
decD06 = context.devices.get('Decoder06')

# if context.devices.has('Decoder07'):
decD07 = context.devices.get('Decoder07')

# if context.devices.has('Decoder08'):
decD08 = context.devices.get('Decoder08')

# if context.devices.has('Decoder09'):
decD09 = context.devices.get('Decoder09')

# if context.devices.has('Decoder10'):
decD10 = context.devices.get('Decoder10')

# if context.devices.has('Decoder11'):
decD11 = context.devices.get('Decoder11')

# if context.devices.has('Decoder12'):
decD12 = context.devices.get('Decoder12')

# if context.devices.has('Switcher'):
dvSwt = context.devices.get('Switcher')

# if context.devices.has('dvHW'):
dvTV = context.devices.get('dvHW')

TV_HOST = "192.168.12.32"
TV_PORT = 8002

decoders = [decD01, decD02, decD03, decD04, decD05, decD06,
            decD07, decD08, decD09, decD10, decD11, decD12]

decIP   = [ "192.168.0.21", "192.168.0.22", "192.168.0.23", "192.168.0.24", "192.168.0.25", "192.168.0.26",
            "192.168.0.27", "192.168.0.28", "192.168.0.29", "192.168.0.30", "192.168.0.31", "192.168.0.32" ]

streamId = [ 301, 302, 303, 304, 305, 306 ]

tvPowerOn = [ "AA 11 01 01 13", 
             "AA 11 02 01 14",
             "AA 11 03 01 15",
             "AA 11 04 01 16",
             "AA 11 05 01 17",
             "AA 11 06 01 18",
             "AA 11 07 01 19",
             "AA 11 08 01 1A",
             "AA 11 09 01 1B",
             "AA 11 0A 01 1C",
             "AA 11 0B 01 1D",
             "AA 11 0C 01 1E",
             "AA 11 0D 01 1F"]

tvPowerOff = [ "AA 11 01 00 12",
             "AA 11 02 00 13",
             "AA 11 03 00 14",
             "AA 11 04 00 15",
             "AA 11 05 00 16",
             "AA 11 06 00 17",
             "AA 11 07 00 18",
             "AA 11 08 00 19",
             "AA 11 09 00 1A",
             "AA 11 0A 00 1B",
             "AA 11 0B 00 1C",
             "AA 11 0C 00 1D",
             "AA 11 0D 00 1E"]

preset_1 = [ [2,3,6,7], 1, 4, 5, 9]

preset_2 = [ [1, 2, 5, 6], [3, 4, 7, 8]]

preset_3 = [ 1, 2, 3, 4, 5, 6, 7, 8]

displayOutput = [ 11, 12, 13, 14, 15, 
                 21, 22,
                 31, 32, 33, 34, 35, 36, 37, 38]

btnInputs   = [ 101, 102, 103, 104, 105, 106, 107, 108 ]

nSelectedPreset = 0
nSelectedOutput = 0


def handlePreset1(e):
    selectedValue = e.id
    printdict = str(e.__dict__)
    if(e.value):
        context.log.info('==> handling preset1')
        context.log.info(printdict)
        for command in tvPreset1:
            time.sleep(1)
            context.log.info(f"Sending command: {command}")
            dvTV.send(bytes.fromhex(command))

def handlePowerOn(e):
    selectedValue = e.id
    printdict = str(e.__dict__)
    if(e.value):
        context.log.info('==> handling power on')
        context.log.info(printdict)
        for command in tvPowerOn:
            time.sleep(1)
            context.log.info(f"Sending command: {command}")
            dvTV.send(bytes.fromhex(command))

def handlePowerOff(e):
    selectedValue = e.id
    printdict = str(e.__dict__)
    if(e.value):
        context.log.info('==> handling power off')
        context.log.info(printdict)
        for command in tvPowerOff:
            time.sleep(1)
            context.log.info(f"Sending command: {command}")
            dvTV.send(bytes.fromhex(command))

def handleSerialPortReturn(e):
    printdict = str(e.__dict__)
    #context.log.info('==> handling serial port return')
    received_data = e.arguments["data"]
    printdata = received_data.hex(" ")
    #print(printdict)
    dvTP.port[1].send_command("^TXT-1,0," + printdata + "\r")

def handleInputChange(e):
    selectedValue = e.id
    global nselectedPreset
    global nselectedOutput
    printdict = str(e.__dict__)
    # if(e.value):
    #     context.log.info('==> handling input change')
    #     context.log.info(printdict)
    #     # send command to switch
    #     for IP in decIP:
    #         time.sleep(1)
    #         context.log.info(f"Sending command to switcher for decoder IP: {IP}")
    #         # dvSwt.send(f"SWITCH {IP}")
    #         dvTP.port[1].send_command(f"^TXT-1,0,SWITCH {IP}\r")
    if isinstance(nselectedOutput, list):
        for screen in nselectedOutput:
            context.log.info(f"Switching output {screen} to input {selectedValue}")
            #dvTP.port[1].send_command(f"^TXT-1,0,SWITCH {screen} TO PRESET {nselectedPreset}\r")
            dvSwt.send(f"SWITCH {screen} TO PRESET {nselectedPreset}")
            dvSwt.send(f"switch {decIP[screen]} {streamId[selectedValue]}")
           

# def handleOutputChange(e):
#     global nSelectedPreset
#     global nSelectedOutput
#     selectedValue = e.id
#     nSelectedPreset = selectedValue // 10
#     nSelectedOutput = selectedValue % 10

dvTP.port[1].button[1].watch(handlePowerOn)
dvTP.port[1].button[2].watch(handlePowerOff)
dvTP.port[1].button[3].watch(handlePreset1)
dvTP.port[1].button[4].watch(handleInputChange)

dvTV.receive.listen(handleSerialPortReturn)



for btn in displayOutput:
    dvTP.port[1].button[btn].watch(handleOutputChange)


# leave this as the last line in the Python script
context.run(globals())
