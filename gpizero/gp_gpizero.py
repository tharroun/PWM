import sys
import evdev # type: ignore
import math
import sys
import asyncio
import gpiozero  # type: ignore
from gpiozero.pins.lgpio import LGPIOFactory # type: ignore
import time

sys.path.append('/home/tah/GitHub/TAH-ROBOT/gamepad')
from gamepad_usb import Gamepad # type: ignore

running     = True
PWM_PIN_1   = 17
PWM_PIN_2   = 22
PWM_FREQ    = 1000           
MAX_PWM     = 0.90

# -----------------------------------
async def listen_00(dev : Gamepad):
    global running

    factory = LGPIOFactory(chip=0)

    chip_info = factory._get_board_info()
    print(chip_info)
    device1 = gpiozero.PWMOutputDevice(PWM_PIN_1,frequency=PWM_FREQ,pin_factory=factory)
    device1.value=0
    device2 = gpiozero.PWMOutputDevice(PWM_PIN_2,frequency=PWM_FREQ,pin_factory=factory)
    device2.value=0


    absinfo = dev.gamepad.absinfo(evdev.ecodes.ABS_Y)

    print("runing")
    async for ev in dev.gamepad.async_read_loop():
        #print("00:",evdev.categorize(ev),ev.value)
        if ev.code == evdev.ecodes.BTN_MODE and ev.value == 0:
            running = False
            break
        if ev.type ==  evdev.ecodes.EV_ABS :
            if ev.code == evdev.ecodes.ABS_Y : 
                speed = math.fabs(ev.value*MAX_PWM/absinfo.max)
                if speed < 0.01 : speed=0
                if ev.value < 0:
                    print(f"CW :{speed}")
                    device1.value=speed
                    device2.value=0
                else:
                    print(f"CCW:{speed}")
                    device1.value=0
                    device2.value=speed
    
    device1.value=0
    device1.off()
    device1.close()
    device2.value=0
    device2.off()
    device2.close()
    factory.close()
# -----------------------------------

# -----------------------------------
async def gamepad_control() :
    my_gamepad = Gamepad()

    loop   = asyncio.get_running_loop()
    future = await asyncio.gather(listen_00(my_gamepad))  

    my_gamepad.deinit()
# -----------------------------------


if __name__ == "__main__":
    asyncio.run(gamepad_control())