"""Task Overview:
The Circuit Playground is continuously checking the values from the accelerometer. Map the accelerometer values to RGB values for the NeoPixels:
    - The accelerometer has a minimum of -9.81 and a maximum of 9.81
    - Map the values so that:
        -9.81 -> 0
        9.81  -> 255
    - The different axis of the accelerometer should control different colors on the Circuit Playground NeoPixels:
        - X -> Red
        - Y -> Green
        - Z -> Blue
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

    # Accelerometer Color Mixer
    from adafruit_circuitplayground.express import cpx
    import time

    cpx.pixels.brightness = 0.3


    # Convert acceleration to an RGB color from 0 to 255 (from online resources)
    def acceleration_to_color(value):
        color_value = int((value + 9.8) * 255 / 19.6)

        if color_value < 0:
            return 0
        if color_value > 255:
            return 255
        return color_value


    while True:
        x, y, z = cpx.acceleration

        red = acceleration_to_color(x)
        green = acceleration_to_color(y)
        blue = acceleration_to_color(z)

        cpx.pixels.fill((red, green, blue))
        cpx.pixels.show()

        time.sleep(0.05)