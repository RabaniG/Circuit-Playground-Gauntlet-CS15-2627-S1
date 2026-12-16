"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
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

    # Nursery Rhyme Music Player
    from adafruit_circuitplayground.express import cpx
    import time

    NOTE_C = 262
    NOTE_D = 294
    NOTE_E = 330
    NOTE_G = 392

    # Mary Had a Little Lamb (Got this from online)
    TUNE = [
        (NOTE_E, 0.3), (NOTE_D, 0.3), (NOTE_C, 0.3), (NOTE_D, 0.3),
        (NOTE_E, 0.3), (NOTE_E, 0.3), (NOTE_E, 0.6),
        (NOTE_D, 0.3), (NOTE_D, 0.3), (NOTE_D, 0.6),
        (NOTE_E, 0.3), (NOTE_G, 0.3), (NOTE_G, 0.6),
        (NOTE_E, 0.3), (NOTE_D, 0.3), (NOTE_C, 0.3), (NOTE_D, 0.3),
        (NOTE_E, 0.3), (NOTE_E, 0.3), (NOTE_E, 0.3), (NOTE_E, 0.3),
        (NOTE_D, 0.3), (NOTE_D, 0.3), (NOTE_E, 0.3), (NOTE_D, 0.3),
        (NOTE_C, 0.6),
    ]

    print("Press Button A or Button B to play the tune")

    last_a = cpx.button_a
    last_b = cpx.button_b

    while True:
        current_a = cpx.button_a
        current_b = cpx.button_b

        if (current_a and not last_a) or (current_b and not last_b):
            for frequency, duration in TUNE:
                cpx.play_tone(frequency, duration)
                time.sleep(0.05)

            while cpx.button_a or cpx.button_b:
                time.sleep(0.02)

            current_a = cpx.button_a
            current_b = cpx.button_b

        last_a = current_a
        last_b = current_b
        time.sleep(0.02)