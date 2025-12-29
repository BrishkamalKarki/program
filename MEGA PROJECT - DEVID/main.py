import speech_recognition as sr    # convert human speech into written text
import webbrowser                  # open web pages using the system's default web browser
import pyttsx3                     # cross-platform text to speech library

recognizer=sr.Recognizer()        # creates a instance of class provided by the SpeechRecognition library in varible recognizer
engine=pyttsx3.init()             # init() is a function provided by the pyttsx3 module
                                  # engine is the object returned by the init() function
                                  # initializes the TTS engine

def voice(txt):
    engine.say(txt)
    engine.runAndWait()
    print()

if (__name__=="__main__"):
    voice("Initializing DEVID....")

    # obtain audio from the microphone
    with sr.Microphone() as source:
        print("Say something!")
        audio = recognizer.listen(source)

    # recognize speech using Sphinx
    try:
        print("Sphinx thinks you said " + recognizer.recognize_sphinx(audio))
    except sr.UnknownValueError:
        print("Sphinx could not understand audio")
    except sr.RequestError as e:
        print("Sphinx error; {0}".format(e))





