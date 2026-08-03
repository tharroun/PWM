import lgpio
import time

PWM_PIN_1       = 23 # 17
PWM_PIN_2       = 25 # 22
PWM_FREQ        = 1500           
PWM_DUTY_CYCLE  = 50

chip = lgpio.gpiochip_open(0)
if chip < 0: exit()
chip_info = lgpio.gpio_get_chip_info(chip)
print(chip_info)

try:
    in_1 = lgpio.gpio_claim_output(chip, PWM_PIN_1, level=0, lFlags=lgpio.SET_PULL_NONE)
    line_info = lgpio.gpio_get_line_info(chip,PWM_PIN_1)
    print(line_info)
    in_2 = lgpio.gpio_claim_output(chip, PWM_PIN_2, level=0, lFlags=lgpio.SET_PULL_NONE)
    line_info = lgpio.gpio_get_line_info(chip,PWM_PIN_2)
    print(line_info)


    while True:
        print("part 1")
        lgpio.tx_pwm(chip, PWM_PIN_1, PWM_FREQ, PWM_DUTY_CYCLE, 0, 0)
        lgpio.tx_pwm(chip, PWM_PIN_2, PWM_FREQ, 0, 0, 0)
        time.sleep(5)

        print("pause")
        lgpio.tx_pwm(chip, PWM_PIN_1, PWM_FREQ, 0, 0, 0)
        lgpio.tx_pwm(chip, PWM_PIN_2, PWM_FREQ, 0, 0, 0)
        time.sleep(1)

        print("part 2")
        lgpio.tx_pwm(chip, PWM_PIN_1, PWM_FREQ, 0, 0, 0)
        lgpio.tx_pwm(chip, PWM_PIN_2, PWM_FREQ, PWM_DUTY_CYCLE, 0, 0)
        time.sleep(5)
        
        print("pause")
        lgpio.tx_pwm(chip, PWM_PIN_1, PWM_FREQ, 0, 0, 0)
        lgpio.tx_pwm(chip, PWM_PIN_2, PWM_FREQ, 0, 0, 0)
        time.sleep(1)

except KeyboardInterrupt:
    print("\nExiting and cleaning up...")
    lgpio.gpio_write(chip, PWM_PIN_1, 0)  # 
    lgpio.gpio_free(chip, PWM_PIN_1)      # Release the claimed pin
    lgpio.gpio_write(chip, PWM_PIN_2, 0)  # 
    lgpio.gpio_free(chip, PWM_PIN_2)      # Release the claimed pin
    lgpio.gpiochip_close(chip)            # Close the GPIO chip handle