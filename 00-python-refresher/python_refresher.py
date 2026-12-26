# PYTHON REFRESHER for RogerThatCircuit
# Press the green Run button (or F5) and compare the code with the Shell below.
# No Pico needed yet. Lines that start with # are notes; Python skips them.

import time   # "import" borrows ready-made tools. This one handles time.


# 1. VARIABLES: names that hold values
print("--- 1. Variables ---")
color = "blue"        # text (a string) goes in quotes
blinks = 5           # whole number (int)
wait = 0.5           # decimal number (float)
light_on = True      # True or False (bool)
print("The", color, "LED will blink", blinks, "times")


# 2. IF / ELSE: make a decision
#    = stores a value, == compares two values
print("--- 2. If / else ---")
if light_on == True:
    print("The light is on")     # the 4 spaces show this line is inside the if
else:
    print("The light is off")


# 3. LISTS and FOR: do something for each item
print("--- 3. Lists and for ---")
leds = ["red", "yellow", "green","blue"]
print("The first one is", leds[0])     # counting starts at 0
for led in leds:
    print("Testing the", led, "LED")


# 4. FUNCTIONS: name a set of steps so you can reuse them
print("--- 4. Functions ---")
def blink(name, times):
    for i in range(times):       # range(3) gives 0, 1, 2
        print(name, "ON")
        time.sleep(wait)         # pause, in seconds
        print(name, "off")
        time.sleep(wait)

blink(color, blinks)


# 5. WHILE: repeat as long as something is true
print("--- 5. While ---")
count = 3
while count > 0:
    print(count)
    count = count - 1
print("Liftoff!")

# On the Pico you will see "while True:", which repeats forever.
# That is how a light keeps blinking. The red Stop button ends it.


# YOUR TURN: change something, then run it again
#   a) Change color to "green" and blinks to 5
#   b) Add "blue" to the leds list
#   c) Write a new line at the bottom that blinks "yellow" 2 times
#      (hint: look at how blink is used in part 4)

blink(leds[1], blinks)
