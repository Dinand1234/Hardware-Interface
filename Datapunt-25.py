from machine import Pin, ADC
import time

PIN_LDR = 4        
PIN_GROEN = 18
PIN_GEEL = 17
PIN_ROOD = 16

T1 = 350   
T2 = 700   

led_groen = Pin(PIN_GROEN, Pin.OUT)
led_geel = Pin(PIN_GEEL, Pin.OUT)
led_rood = Pin(PIN_ROOD, Pin.OUT)

adc = ADC(Pin(PIN_LDR))
adc.atten(ADC.ATTN_11DB)      
adc.width(ADC.WIDTH_12BIT)    

def zet_leds(groen, geel, rood):
    led_groen.value(1 if groen else 0)
    led_geel.value(1 if geel else 0)
    led_rood.value(1 if rood else 0)

zet_leds(True, False, False)

print("=== Lake Side Mania - Prototype gestart ===")
print("T1 =", T1, "| T2 =", T2)

while True:
    sensorwaarde = adc.read()  

    if sensorwaarde < T1:
        status = "VEILIG"
        zet_leds(True, False, False)
    elif sensorwaarde < T2:
        status = "WAARSCHUWING"
        zet_leds(False, True, False)
    else:
        status = "GEVAAR"
        zet_leds(False, False, True)

    print("Sensorwaarde:", sensorwaarde, "| Status:", status)

    time.sleep(0.2)
