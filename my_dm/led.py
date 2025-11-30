from machine import Pin
import utime

led = Pin(25, Pin.OUT)
key = Pin(0, Pin.IN, Pin.PULL_UP)
red = Pin(1, Pin.OUT)
green = Pin(2, Pin.OUT)
blue = Pin(3, Pin.OUT)
key_status = True
#在按钮中 0 表示按下，1 表示松开
def ledkey_status():
    global key_status
    if key.value() == 0:
        utime.sleep_ms(10)
        if key.value() == 0:
            key_status = not key_status
        while key.value() == 0:
            
            utime.sleep_ms(10)
            
        
    
"""       


def red_status(status):
    if status == 1:
        red.value(1)
    else:
        red.value(0)

def green_status(status):
    if status == 1:
        green.value(1)
    else:
        green.value(0)

def blue_status(status):
    if status == 1:
        blue.value(1)
    else:
        blue.value(0)

def rgb_on():
    red.value(1)
    green.value(1)
    blue.value(1)

def rgb_off():
    red.value(0)
    green.value(0)
    blue.value(0) """

while True:
    ledkey_status()
    print("############################")
    print(key_status)
    print(key.value())
    utime.sleep(.01)
