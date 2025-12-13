import os
import eel

from engine.features import *
from engine.command import *
from engine.auth import recoganize
def start():
    eel.init("www")
    playAssistantSound()
    @eel.expose
    def init():
     subprocess.call([r'device.bat'])   
     eel.hideLoader()
     speak("Ready for Face Authentification")
     flag = recoganize.AuthenticateFace()
     if flag == 1:
         eel.hideFaceAuth()
         speak("Face Authentification Successful")
         eel.hideFaceAuthSuccess()
         speak("Hello,Welcome Aditya,How Can I Help You")
         eel.hideStart()
         playAssistantSound()
     else:
         speak("Face Authentification Fail")    

    os.system('start msedge.exe --app="http://localhost:8000/index.html"')
    eel.start('index.html',mode=None,host='localhost',block=True)