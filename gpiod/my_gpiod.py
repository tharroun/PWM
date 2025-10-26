import gpiod
import time

PWM_PIN = 17
PWM_FREQ = 1000           # PWM frequency in Hz
PWM_DUTY_CYCLE_START = 0  # Initial duty cycle in %
PWM_DUTY_CYCLE_END = 100  # End duty cycle in %

chip = gpiod.Chip("/dev/gpiochip4")

chip_info = chip.get_info()
print(chip_info)

line_config={PWM_PIN: gpiod.LineSettings(direction    = gpiod.line.Direction.OUTPUT, 
                                         output_value = gpiod.line.Value.ACTIVE)}
try: 
    request = chip.request_lines(config=line_config)
    line_info = chip.get_line_info(PWM_PIN)
    print(line_info)
    
    while True:
        period = 1/PWM_FREQ
        for duty_cycle in range(PWM_DUTY_CYCLE_START, PWM_DUTY_CYCLE_END + 1, 10):
            time_on = duty_cycle/(PWM_FREQ*100)
            time_off = period-time_on
            print(f"Setting duty cycle to {duty_cycle}%")
            for i in range(2000):   
                request.set_value(PWM_PIN, gpiod.line.Value.ACTIVE)
                time.sleep(time_on)
                request.set_value(PWM_PIN, gpiod.line.Value.INACTIVE)
                time.sleep(time_off)

except KeyboardInterrupt:
    print("\nExiting and cleaning up...")
    request.set_value(PWM_PIN, gpiod.line.Value.INACTIVE)
    request.release()
    chip.close()
