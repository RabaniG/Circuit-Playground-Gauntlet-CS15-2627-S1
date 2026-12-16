"""Task Overview:
The Circuit Playground Express in continuously checking its accelerometer values. There should be a deadzone for both x and y that ranges between -1 and 1 to indicate being level on that axis.
    - If x > 1 then pixels 5-9 should light up red
    - If x < 1 then pixels 0-4 should light up red
    - If y > 1 then pixels 0-2 and 7-9 should light up red
    - If y < 1 then pixels 2-7 should light up red
    - If the Circuit Playground is in the deadzone for both x and y, all 10 pixels should light up green
    - If the Circuit Playground is not in the deadzone, then it should also start a tone to indicate that it is not level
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

    # Level Indicator
    from adafruit_circuitplayground.express import cpx
    import time

    LEVEL_COLOR = (0, 255, 0)
    X_NEGATIVE_COLOR = (255, 0, 0)
    X_POSITIVE_COLOR = (255, 128, 0)
    Y_NEGATIVE_COLOR = (0, 0, 255)
    Y_POSITIVE_COLOR = (0, 255, 255)

    cpx.pixels.brightness = 0.3
    previous_x_tilt = 99
    previous_y_tilt = 99

    while True:
        x, y, z = cpx.acceleration

        x_tilt = 0
        y_tilt = 0

        if x < -1:
            x_tilt = -1
        elif x > 1:
            x_tilt = 1

        if y < -1:
            y_tilt = -1
        elif y > 1:
            y_tilt = 1

        if x_tilt != previous_x_tilt or y_tilt != previous_y_tilt:
            cpx.pixels.fill((0, 0, 0))

            if x_tilt == 0 and y_tilt == 0:
                cpx.pixels.fill(LEVEL_COLOR)
                cpx.stop_tone()
                print("Circuit Playground is level")
            else:
                if x_tilt < 0:
                    cpx.pixels[0] = X_NEGATIVE_COLOR
                    frequency = 262
                    print("Tilt on X axis: negative")
                elif x_tilt > 0:
                    cpx.pixels[0] = X_POSITIVE_COLOR
                    frequency = 330
                    print("Tilt on X axis: positive")

                if y_tilt < 0:
                    cpx.pixels[1] = Y_NEGATIVE_COLOR
                    print("Tilt on Y axis: negative")
                    if x_tilt == 0:
                        frequency = 392
                elif y_tilt > 0:
                    cpx.pixels[1] = Y_POSITIVE_COLOR
                    print("Tilt on Y axis: positive")
                    if x_tilt == 0:
                        frequency = 494

                cpx.start_tone(frequency)

            cpx.pixels.show()
            previous_x_tilt = x_tilt
            previous_y_tilt = y_tilt

        time.sleep(0.1)