# import os
# import eel # type: ignore

# from engine.features import *
# from engine.command import *
# from engine.auth import recoganize
# def start():
    
#     eel.init("www")

#     playAssistantSound()
#     @eel.expose
#     def init():
#         subprocess.call([r'device.bat'])
#         eel.hideLoader()
#         speak("Ready for Face Authentication")
#         flag = recoganize.AuthenticateFace()
#         if flag == 1:
#             eel.hideFaceAuth()
#             speak("Face Authentication Successful")
#             eel.hideFaceAuthSuccess()
#             speak("Hello, Welcome Sir, How can i Help You")
#             eel.hideStart()
#             #playAssistantSound()
#         else:
#             speak("Face Authentication Fail")
#     os.system('start msedge.exe --app="http://localhost:8000/index.html"')

#     eel.start('index.html', mode=None, host='localhost', block=True)

import os
import webbrowser
import eel

from engine.features import *
from engine.command import *
from engine.auth import recoganize

def start():
    eel.init("www")

    # playAssistantSound()   # disable for macOS

    @eel.expose
    def init():
        eel.hideLoader()
        speak("Ready for Face Authentication")
        flag = recoganize.AuthenticateFace()
        if flag == 1:
            eel.hideFaceAuth()
            speak("Face Authentication Successful")
            eel.hideFaceAuthSuccess()
            speak("Hello, Welcome Sir, How can I help you?")
            eel.hideStart()
        else:
            speak("Face Authentication Failed")

    webbrowser.open("http://localhost:8000/index.html")
    eel.start('index.html', mode=None, host='localhost', block=True)
