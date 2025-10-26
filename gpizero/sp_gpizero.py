import gpiozero
from gpiozero.pins.lgpio import LGPIOFactory
import time
import numpy

PWM_PIN_1       = 17
PWM_PIN_2       = 27
PWM_FREQ        = 1000           
PWM_DUTY_CYCLE  = 0.02
dc = numpy.linspace(0.02,0.5,num=50,endpoint=True)

factory = LGPIOFactory(chip=0)

chip_info = factory._get_board_info()
print(chip_info)

try: 
    device1 = gpiozero.PWMOutputDevice(PWM_PIN_1,frequency=PWM_FREQ,pin_factory=factory)
    device1.value=0
    device2 = gpiozero.PWMOutputDevice(PWM_PIN_2,frequency=PWM_FREQ,pin_factory=factory)
    device2.value=0
    
    while True:
        for i in range(50):
            print(f"{dc[i]}")
            device1.value=0
            device2.value=dc[i]
            time.sleep(0.04)

        print("pause")
        device1.value=0
        device2.value=0
        time.sleep(2)

except KeyboardInterrupt:
    print("\nExiting and cleaning up...")
    device1.value=0
    device1.off()
    device1.close()
    device2.value=0
    device2.off()
    device2.close()
    factory.close()
