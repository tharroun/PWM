import gpiozero  # type: ignore
from gpiozero.pins.lgpio import LGPIOFactory # type: ignore
import time

PWM_PIN_1       = 17
PWM_PIN_2       = 27
PWM_FREQ        = 2500           
PWM_DUTY_CYCLE  = 0.45

factory = LGPIOFactory(chip=0)

chip_info = factory._get_board_info()
print(chip_info)

try: 
    device1 = gpiozero.PWMOutputDevice(PWM_PIN_1,frequency=PWM_FREQ,pin_factory=factory)
    device1.value=0
    device2 = gpiozero.PWMOutputDevice(PWM_PIN_2,frequency=PWM_FREQ,pin_factory=factory)
    device2.value=0
    
    while True:
        print("part 1")
        device1.value=PWM_DUTY_CYCLE
        device2.value=0
        time.sleep(30)

        print("pause")
        device1.value=0
        device2.value=0
        time.sleep(1)

        print("part 2")
        device1.value=0
        device2.value=PWM_DUTY_CYCLE
        time.sleep(30)

        print("pause")
        device1.value=0
        device2.value=0
        time.sleep(1)

except KeyboardInterrupt:
    print("\nExiting and cleaning up...")
    device1.value=0
    device1.off()
    device1.close()
    device2.value=0
    device2.off()
    device2.close()
    factory.close()
