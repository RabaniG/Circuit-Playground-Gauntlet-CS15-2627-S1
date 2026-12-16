"""Task Overview:
Whenever the light detected by the Circuit Playground Express drops below a certain threshold:
    - The NeoPixels light up.

Whenever the light detected rises above a certain threshold:
    - The NeoPixels turn off.
You may choose the threshold value so that the program works in an expected way.
"""

from adafruit_circuitplayground.express import cpx

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on

    # Photoresistor Night Light
    from adafruit_circuitplayground.express import cpx
    import time

    DARK_THRESHOLD = 15
    BRIGHT_THRESHOLD = 25
    light_is_on = False

    cpx.pixels.brightness = 0.3
    cpx.pixels.fill((0, 0, 0))
    cpx.pixels.show()

    while True:
        light_level = cpx.light

        if light_level < DARK_THRESHOLD and not light_is_on:
            light_is_on = True
            cpx.pixels.fill((255, 180, 90))
            cpx.pixels.show()
        elif light_level > BRIGHT_THRESHOLD and light_is_on:
            light_is_on = False
            cpx.pixels.fill((0, 0, 0))
            cpx.pixels.show()

        time.sleep(0.2)