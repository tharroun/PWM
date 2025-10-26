import lgpio
import time
import math

PWM_PIN_1       = 17
PWM_PIN_2       = 27
ENC_PIN_A       = 23
ENC_PIN_B       = 24
PWM_FREQ        = 1000           
PWM_DUTY_CYCLE  = 10

pos = 0
lastGpio = None
levA = 0
levB = 0
rotations = 0
t1 = time.perf_counter()
t2 = time.perf_counter()

def _pulse(gchip, ggpio, level, tick):
    global pos
    global lastGpio
    global levA
    global levB
    global rotations
    global t1,t2

    if ggpio == ENC_PIN_A:
        levA = level
    else:
        levB = level
    
    if ggpio != lastGpio: # debounce
        lastGpio = ggpio
        if ggpio == ENC_PIN_A and level == 1:
            if levB == 1:
                pos += -1
        elif ggpio == ENC_PIN_B and level == 1:
            if levA == 1:
                pos += 1
    if pos==304:
        rotations += 1
        pos        = 0
        t2 = tick
        rpm = 60E9/(t2-t1)
        t1 = t2
        print(f"rpm : {rpm}")

# --------------------------------------------------

chip = lgpio.gpiochip_open(4)
if chip < 0: exit()
chip_info = lgpio.gpio_get_chip_info(chip)
print(chip_info)

result    = lgpio.gpio_claim_output(chip, PWM_PIN_1)
line_info = lgpio.gpio_get_line_info(chip,PWM_PIN_1)
print(result, line_info)
result    = lgpio.gpio_claim_output(chip, PWM_PIN_2)
line_info = lgpio.gpio_get_line_info(chip,PWM_PIN_2)
print(result, line_info)

result    = lgpio.gpio_claim_alert(chip, ENC_PIN_A, lgpio.BOTH_EDGES)
cbA       = lgpio.callback(chip, ENC_PIN_A, lgpio.BOTH_EDGES, _pulse)
line_info = lgpio.gpio_get_line_info(chip,ENC_PIN_A)
print(result, line_info)
result    = lgpio.gpio_claim_alert(chip, ENC_PIN_B, lgpio.BOTH_EDGES)
cbB       = lgpio.callback(chip, ENC_PIN_B, lgpio.BOTH_EDGES, _pulse)
line_info = lgpio.gpio_get_line_info(chip, ENC_PIN_B)
print(result, line_info)

try:
    print("Running")
    lgpio.tx_pwm(chip, PWM_PIN_1, PWM_FREQ, PWM_DUTY_CYCLE, 0, 0)
    lgpio.tx_pwm(chip, PWM_PIN_2, PWM_FREQ, 0, 0, 0)
    time.sleep(10)
    print(f"Rotation : {rotations}")


except KeyboardInterrupt:
    print("\nExiting and cleaning up...")
    cbA.cancel()
    cbB.cancel()
    lgpio.gpio_free(chip, ENC_PIN_A)      # Release the claimed pin
    lgpio.gpio_free(chip, ENC_PIN_B)      # Release the claimed pin
    lgpio.gpio_write(chip, PWM_PIN_1, 0)  # 
    lgpio.gpio_free(chip, PWM_PIN_1)      # Release the claimed pin
    lgpio.gpio_write(chip, PWM_PIN_2, 0)  # 
    lgpio.gpio_free(chip, PWM_PIN_2)      # Release the claimed pin
    lgpio.gpiochip_close(chip)            # Close the GPIO chip handle