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

decoders = [decD01, decD02, decD03, decD04, decD05, decD06,
            decD07, decD08, decD09, decD10, decD11, decD12]

streamId = [ 301, 302, 303, 304, 305, 306 ]

preset_1 = [ [2,3,6,7], 1, 4, 5, 9]

preset_2 = [ [1, 2, 5, 6], [3, 4, 7, 8]]

preset_3 = [ 1, 2, 3, 4, 5, 6, 7, 8]

displayOutput = [ 11, 12, 13, 14, 15, 
                 21, 22,
                 31, 32, 33, 34, 35, 36, 37, 38]

btnInputs   = [ 101, 102, 103, 104, 105, 106, 107, 108 ]

nSelectedPreset = 0
nSelectedOutput = 0


def handlePreset(e):
    selectedValue = e.id - 2
    printdict = str(e.__dict__)
    if(e.value):
        context.log.info('==> handling preset1')
        context.log.info(printdict)
        for dec in decoders:
            dec.send(f"sendser:preset{selectedValue}\r")

def handlePowerOn(e):
    selectedValue = e.id
    printdict = str(e.__dict__)
    if(e.value):
        for dec in decoders:
            dec.send(f"sendser:PowerOn\r")


def handlePowerOff(e):
    selectedValue = e.id
    printdict = str(e.__dict__)
    if(e.value):
        context.log.info('==> handling power off')
        context.log.info(printdict)
        for dec in decoders:
            dec.send(f"sendser:PowerOff\r")

def handleInputChange(e):
    selectedValue = btnInputs.index(e.id)
    global nselectedPreset
    global nselectedOutput
    printdict = str(e.__dict__)
    if isinstance(nselectedOutput, list):
        for screen in nselectedOutput:
            context.log.info(f"Switching output {screen} to input {selectedValue}")
            decoders[screen].send(f"set:{streamId[selectedValue]}\r")
    else:
        context.log.info(f"Switching output {nselectedOutput} to input {selectedValue}")
        decoders[nselectedOutput].send(f"set:{streamId[selectedValue]}\r")
         

def handleOutputChange(e):
    global nSelectedPreset
    global nSelectedOutput
    selectedValue = e.id
    nSelectedPreset = selectedValue // 10
    nSelectedOutput = selectedValue % 10

dvTP.port[1].button[1].watch(handlePowerOn)
dvTP.port[1].button[2].watch(handlePowerOff)
dvTP.port[1].button[3].watch(handlePreset)
dvTP.port[1].button[4].watch(handlePreset)
dvTP.port[1].button[5].watch(handlePreset)
# dvTP.port[1].button[4].watch(handleInputChange)

# dvTV.receive.listen(handleSerialPortReturn)



for btn in displayOutput:
    dvTP.port[1].button[btn].watch(handleOutputChange)

for btn in btnInputs:
    dvTP.port[1].button[btn].watch(handleInputChange)


# leave this as the last line in the Python script
context.run(globals())
