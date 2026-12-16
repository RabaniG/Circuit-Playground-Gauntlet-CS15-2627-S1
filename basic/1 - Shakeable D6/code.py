"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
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

    # Shakeable D6
    from adafruit_circuitplayground.express import cpx
    import random
    import time

    cpx.pixels.brightness = 0.3
    cpx.pixels.fill((0, 0, 0))
    cpx.pixels.show()

    print("Shake the Circuit Playground to roll the die")

    while True:
        if cpx.shake():
            roll = random.randint(1, 6)
            print("You rolled:", roll)

            cpx.pixels.fill((0, 0, 0))
            for pixel_index in range(roll):
                cpx.pixels[pixel_index] = (255, 255, 255)
            cpx.pixels.show()

            while cpx.shake():
                time.sleep(0.1)

        time.sleep(0.02)