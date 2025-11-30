#这个代码实现了按下按键，LED灯会亮，再次按下按键，LED灯会灭。
from machine import Pin
import utime 

#初始化LED灯和按键
led = Pin(25, Pin.OUT)
key = Pin(0, Pin.IN, Pin.PULL_UP) 
# key = Pin(0, Pin.IN) 

#打开主板自带的LED灯
def led_on():
  led.value(1) 

#关闭主板自带的LED灯
def led_off():
  led.value(0) 


    

value_key =0
#true led_on    false led_off
def press_state():
    global value_key
    if key.value() == 0:
        utime.sleep_ms(10)
        if key.value() == 0:
            value_key  = value_key + 1
            print("press")
            print(value_key)
            print("========================")
            
        while key.value() == 0:
            utime.sleep_ms(10)
        
        
    
        if value_key%2==0:
            led_on()
        else:
            led_off()           
        # print("key.value()=%d" % key.value())
        # print("value_key=%d" % value_key)
        

while True:
    press_state()
    print(key.value())
    utime.sleep(.1)
  
