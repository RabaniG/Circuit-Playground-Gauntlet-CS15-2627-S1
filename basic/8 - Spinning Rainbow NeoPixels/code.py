"""Task Overview:
Program a spinning rainbow on the NeoPixels. Each NeoPixel should start as a different color. Then the colors should move over by one position every 0.25 seconds.
    - When the switch is True the colors should shift clockwise
    - When the switch is False, the colors should shift counterclockwise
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

    # Spinning Rainbow NeoPixels
    from adafruit_circuitplayground.express import cpx
    import time

    cpx.pixels.brightness = 0.3


    # Convert a wheel position into an RGB rainbow color
    def color_wheel(position):
        position = position % 256

        if position < 85:
            return (255 - position * 3, position * 3, 0)
        if position < 170:
            position -= 85
            return (0, 255 - position * 3, position * 3)

        position -= 170
        return (position * 3, 0, 255 - position * 3)


    rainbow_offset = 0

    while True:
        for pixel_index in range(10):
            # Give each pixel a different place in the 256 color rainbow
            # Shift that place each frame to make the colors move
            color_position = pixel_index * 256 // 10 + rainbow_offset
            cpx.pixels[pixel_index] = color_wheel(color_position)

        cpx.pixels.show()

        # The slide switch sets the direction of the rainbow
        if cpx.switch:
            rainbow_offset += 4
        else:
            rainbow_offset -= 4

        time.sleep(0.05)