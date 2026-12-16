"""Task Overview:
Your Circuit Playground will represent binary numbers using the NeoPixels and then print the converted value as a base 10 number to the terminal.
    - 0 will be represented by a blank NeoPixel
    - 1 will be represented by a white NeoPixel
    - The Circuit Playground will start blank, waiting for input.
Starting from pixel 0, the circuit playground will do the following:
    - When Button A is pressed, the next NeoPixel will be a 0.
    - When Button B is pressed, the next NeoPixel will be a 1.
    - When all 10 values have been assigned, convert the number to base 10 and print it to the terminal

If you have a binary number stored as a string, such as this:
"1011010010"

You can convert it to a decimal value like this:
value = int("1011010010", 2)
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

    # Binary Number Converter
    from adafruit_circuitplayground.express import cpx
    import time

    bits = []
    last_a = cpx.button_a
    last_b = cpx.button_b

    cpx.pixels.brightness = 0.3
    cpx.pixels.fill((0, 0, 0))
    cpx.pixels.show()

    print("Button A enters 0 | Button B enters 1")
    print("Enter ten bits, starting with the most significant bit")

    while True:
        current_a = cpx.button_a
        current_b = cpx.button_b
        new_bit = None

        if current_a and not last_a and current_b and not last_b:
            print("Press one button at a time")
        elif current_a and not last_a:
            new_bit = 0
        elif current_b and not last_b:
            new_bit = 1

        if new_bit is not None:
            bits.append(new_bit)
            pixel_index = len(bits) - 1

            # Red represents 0 and green represents 1
            if new_bit == 0:
                cpx.pixels[pixel_index] = (255, 0, 0)
            else:
                cpx.pixels[pixel_index] = (0, 255, 0)

            cpx.pixels.show()
            print("Entered bit", len(bits), ":", new_bit)

            if len(bits) == 10:
                decimal_value = 0
                binary_number = ""

                # Convert the bits to decimal from left to right
                for bit in bits:
                    decimal_value = decimal_value * 2 + bit
                    binary_number += str(bit)

                print("Binary:", binary_number)
                print("Decimal:", decimal_value)
                time.sleep(2)

                bits = []
                cpx.pixels.fill((0, 0, 0))
                cpx.pixels.show()
                print("Enter the next ten-bit number")

        last_a = current_a
        last_b = current_b
        time.sleep(0.02)