"""Task Overview:
Create a reaction game that can be played with 2 players. One player will be "Red" and the other "Blue". Red will have the Button A and Blue will have Button B. When the NeoPixels all turn white, the player who presses their button first wins. If a player presses early, they lose. The events in the game should carry out as below:
    - At the start of the game, NeoPixels 0-4 will be red and NeoPixels 5-9 should be blue.
    - The game should wait for a random number of seconds and then turn the NeoPixels all white (do not use sleep as it will not catch if someone pressed early)
    - If someone pressed early, they lose and their opponent wins.
    - If nobody pressed early, the person who pressed first after the lights turned white wins.
    - Display the color of the winner on all the NeoPixels
    - Include a sound when showing the winner.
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

    # Reaction Game
    from adafruit_circuitplayground.express import cpx
    import random
    import time

    PLAYER_A_COLOR = (0, 0, 255)
    PLAYER_B_COLOR = (255, 0, 0)
    TIE_COLOR = (255, 180, 0)

    cpx.pixels.brightness = 0.3

    print("Player A uses Button A")
    print("Player B uses Button B")
    print("Wait for the NeoPixels to turn white")

    while True:
        cpx.pixels.fill((0, 0, 40))
        cpx.pixels.show()
        print("Get ready")

        while cpx.button_a or cpx.button_b:
            time.sleep(0.02)

        # Check for false starts during a random 2-5 second wait
        wait_ticks = random.randint(100, 250)
        early_press = ""

        while wait_ticks > 0:
            button_a_pressed = cpx.button_a
            button_b_pressed = cpx.button_b

            if button_a_pressed and button_b_pressed:
                early_press = "both"
                break
            if button_a_pressed:
                early_press = "a"
                break
            if button_b_pressed:
                early_press = "b"
                break

            time.sleep(0.02)
            wait_ticks -= 1

        if early_press:
            if early_press == "both":
                print("Both players pressed early")
                cpx.pixels.fill(TIE_COLOR)
            elif early_press == "a":
                print("Player A pressed early - Player B wins")
                cpx.pixels.fill(PLAYER_B_COLOR)
            else:
                print("Player B pressed early - Player A wins")
                cpx.pixels.fill(PLAYER_A_COLOR)
        else:
            # White lights signal the players to press
            cpx.pixels.fill((255, 255, 255))
            cpx.pixels.show()
            print("GO!")

            while True:
                button_a_pressed = cpx.button_a
                button_b_pressed = cpx.button_b

                if button_a_pressed or button_b_pressed:
                    break

                time.sleep(0.005)

            if button_a_pressed and button_b_pressed:
                print("Tie")
                cpx.pixels.fill(TIE_COLOR)
            elif button_a_pressed:
                print("Player A wins")
                cpx.pixels.fill(PLAYER_A_COLOR)
            else:
                print("Player B wins")
                cpx.pixels.fill(PLAYER_B_COLOR)

        cpx.pixels.show()

        while cpx.button_a or cpx.button_b:
            time.sleep(0.02)

        time.sleep(1)