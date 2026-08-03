import sys
import evdev # pyright: ignore[reportMissingImports]
import math
import asyncio
import lgpio
import time

sys.path.append('/home/tah/GitHub/TAH-ROBOT/gamepad')
from gamepad_usb import Gamepad # pyright: ignore[reportMissingImports]

running     = True
PWM_PIN_1   = 23 # 17
PWM_PIN_2   = 25 # 22
PWM_FREQ    = 200           
MAX_PWM     = 90

# -----------------------------------
async def listen_00(dev : Gamepad):
    global running

    chip = lgpio.gpiochip_open(4)
    if chip < 0: return
    chip_info = lgpio.gpio_get_chip_info(chip)
    print(chip_info)

    res = lgpio.gpio_claim_output(chip, PWM_PIN_1, level=0, lFlags=lgpio.SET_PULL_NONE)
    line_info = lgpio.gpio_get_line_info(chip,PWM_PIN_1)
    print(res,line_info)
    res = lgpio.gpio_claim_output(chip, PWM_PIN_2, level=0, lFlags=lgpio.SET_PULL_NONE)
    line_info = lgpio.gpio_get_line_info(chip,PWM_PIN_2)
    print(res,line_info)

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
                    lgpio.tx_pwm(chip, PWM_PIN_1, PWM_FREQ, speed, 0, 0)
                    lgpio.tx_pwm(chip, PWM_PIN_2, PWM_FREQ, 0, 0, 0)
                else:
                    print(f"CCW:{speed}")
                    lgpio.tx_pwm(chip, PWM_PIN_1, PWM_FREQ, 0, 0, 0)
                    lgpio.tx_pwm(chip, PWM_PIN_2, PWM_FREQ, speed, 0, 0)

    lgpio.gpio_write(chip, PWM_PIN_1, 0)  # 
    lgpio.gpio_free(chip, PWM_PIN_1)      # Release the claimed pin
    lgpio.gpio_write(chip, PWM_PIN_2, 0)  # 
    lgpio.gpio_free(chip, PWM_PIN_2)      # Release the claimed pin
    lgpio.gpiochip_close(chip)            # Close the GPIO chip handle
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