"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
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

    # Capacitive Touch Light Show
    from adafruit_circuitplayground.express import cpx
    import time

    TOUCH_COLORS = [
        (255, 0, 0),
        (255, 128, 0),
        (255, 255, 0),
        (0, 255, 0),
        (0, 255, 255),
        (0, 0, 255),
        (255, 0, 255),
    ]
    pixel_is_on = [False, False, False, False, False, False, False]
    last_touch = [False, False, False, False, False, False, False]

    cpx.pixels.brightness = 0.3
    cpx.pixels.fill((0, 0, 0))
    cpx.pixels.show()


    def toggle_pixel(pixel_index, color):
        pixel_is_on[pixel_index] = not pixel_is_on[pixel_index]

        if pixel_is_on[pixel_index]:
            cpx.pixels[pixel_index] = color
        else:
            cpx.pixels[pixel_index] = (0, 0, 0)

        cpx.pixels.show()


    print("Touch A1-A7 to toggle NeoPixels 0-6")

    while True:
        if cpx.touch_A1 and not last_touch[0]:
            toggle_pixel(0, TOUCH_COLORS[0])

        if cpx.touch_A2 and not last_touch[1]:
            toggle_pixel(1, TOUCH_COLORS[1])

        if cpx.touch_A3 and not last_touch[2]:
            toggle_pixel(2, TOUCH_COLORS[2])

        if cpx.touch_A4 and not last_touch[3]:
            toggle_pixel(3, TOUCH_COLORS[3])

        if cpx.touch_A5 and not last_touch[4]:
            toggle_pixel(4, TOUCH_COLORS[4])

        if cpx.touch_A6 and not last_touch[5]:
            toggle_pixel(5, TOUCH_COLORS[5])

        if cpx.touch_A7 and not last_touch[6]:
            toggle_pixel(6, TOUCH_COLORS[6])

        last_touch[0] = cpx.touch_A1
        last_touch[1] = cpx.touch_A2
        last_touch[2] = cpx.touch_A3
        last_touch[3] = cpx.touch_A4
        last_touch[4] = cpx.touch_A5
        last_touch[5] = cpx.touch_A6
        last_touch[6] = cpx.touch_A7

        time.sleep(0.02)