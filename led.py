from machine import Pin
import utime
# 初始化RGB灯
red = Pin(1, Pin.OUT)
green = Pin(2, Pin.OUT)
blue = Pin(3, Pin.OUT)

# 控制红灯，state=0熄灭，state=其他值点亮
def rgb_red(state):
    if state == 0:
        red.value(0)
    else:
        red.value(1)

# 控制绿灯，state=0熄灭，state=其他值点亮
def rgb_green(state):
    if state == 0:
        green.value(0)
    else:
        green.value(1)

# 控制蓝灯，state=0熄灭，state=其他值点亮
def rgb_blue(state):
    if state == 0:
        blue.value(0)
    else:
        blue.value(1)

# 关闭RGB灯
def rgb_off():
    red.value(0)
    green.value(0)
    blue.value(0)

# 点亮RGB灯，亮白色
def rgb_on():
    red.value(1)
    green.value(1)
    blue.value(1)

# 主循环，每0.5毫秒切换一种颜色
while True:
    rgb_off()
    rgb_red(1)
    utime.sleep(.5)
    
    rgb_off()
    rgb_green(1)
    utime.sleep(.5)
    
    rgb_off()
    rgb_blue(1)
    utime.sleep(.5)
    
    rgb_on()
    utime.sleep(.5)