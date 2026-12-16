"""Task Overview:
Whenever the user presses Button A:
    - Increase the count by 1
Whenever the user presses Button B:
    - Decrease the count by 1
While the count is positive, the count should be represented with:
    - A yellow neopixel lit up in the ones place value
    - A red neopixel lit up in the tens place value
    - A blue neopixel lit up in the hundreds place value
    - If there is overlap, the color should appear as expected when those colors are mixed (ie: red and yellow make orange, blue and red make purple, blue and yellow make green, all 3 should make white in this case)
Do not allow the count to be negative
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

    # Button Counter
    from adafruit_circuitplayground.express import cpx
    import time

    counter = 0
    last_a = cpx.button_a
    last_b = cpx.button_b

    cpx.pixels.brightness = 0.3


    def display_counter():
        # Split the counter into hundreds, tens, and ones
        hundreds = counter // 100
        tens = (counter // 10) % 10
        ones = counter % 10

        cpx.pixels.fill((0, 0, 0))
        # Red, green, and blue represent the hundreds, tens, and ones places
        cpx.pixels[0] = (hundreds * 28, 0, 0)
        cpx.pixels[1] = (0, tens * 28, 0)
        cpx.pixels[2] = (0, 0, ones * 28)
        cpx.pixels.show()

        print("Counter:", counter)
        print("Hundreds:", hundreds, "Tens:", tens, "Ones:", ones)


    display_counter()
    print("Button A adds 1 | Button B subtracts 1")

    while True:
        current_a = cpx.button_a
        current_b = cpx.button_b

        # Keep the counter between 0 and 999
        if current_a and not last_a:
            if counter < 999:
                counter += 1
                display_counter()
        elif current_b and not last_b:
            if counter > 0:
                counter -= 1
                display_counter()

        last_a = current_a
        last_b = current_b
        time.sleep(0.02)