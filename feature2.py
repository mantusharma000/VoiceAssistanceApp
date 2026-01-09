# import os
# from pipes import quote
# import re
# import sqlite3
# import struct
# import subprocess
# import time
# import webbrowser
# from playsound import playsound
# import eel
# import pyaudio
# import pyautogui
# from engine.command import speak
# from engine.config import ASSISTANT_NAME
# # Playing assiatnt sound function
# import pywhatkit as kit
# import pvporcupine
# from hugchat import hugchat


# from engine.helper import extract_yt_term, remove_words
# from hugchat import hugchat

# con = sqlite3.connect("jarvis.db")
# cursor = con.cursor()

# @eel.expose
# def playAssistantSound():
#     music_dir = "www/assets/audio/start_sound.mp3"
#     playsound(music_dir)

    
# def openCommand(query):
#     query = query.replace(ASSISTANT_NAME, "")
#     query = query.replace("open", "")
#     query.lower()

#     app_name = query.strip()

#     if app_name != "":

#         try:
#             cursor.execute(
#                 'SELECT path FROM sys_command WHERE name IN (?)', (app_name,))
#             results = cursor.fetchall()

#             if len(results) != 0:
#                 speak("Opening "+query)
#                 os.startfile(results[0][0])

#             elif len(results) == 0: 
#                 cursor.execute(
#                 'SELECT url FROM web_command WHERE name IN (?)', (app_name,))
#                 results = cursor.fetchall()
                
#                 if len(results) != 0:
#                     speak("Opening "+query)
#                     webbrowser.open(results[0][0])

#                 else:
#                     speak("Opening "+query)
#                     try:
#                         os.system('start '+query)
#                     except:
#                         speak("not found")
#         except:
#             speak("some thing went wrong")

       

# def PlayYoutube(query):
#     search_term = extract_yt_term(query)
#     speak("Playing "+search_term+" on YouTube")
#     kit.playonyt(search_term)


# def hotword():
#     porcupine=None
#     paud=None
#     audio_stream=None
#     try:
       
#         # pre trained keywords    
#         porcupine=pvporcupine.create(keywords=["jarvis","alexa"]) 
#         paud=pyaudio.PyAudio()
#         audio_stream=paud.open(rate=porcupine.sample_rate,channels=1,format=pyaudio.paInt16,input=True,frames_per_buffer=porcupine.frame_length)
        
#         # loop for streaming
#         while True:
#             keyword=audio_stream.read(porcupine.frame_length)
#             keyword=struct.unpack_from("h"*porcupine.frame_length,keyword)

#             # processing keyword comes from mic 
#             keyword_index=porcupine.process(keyword)

#             # checking first keyword detetcted for not
#             if keyword_index>=0:
#                 print("hotword detected")

#                 # pressing shorcut key win+j
#                 import pyautogui as autogui
#                 autogui.keyDown("win")
#                 autogui.press("j")
#                 time.sleep(2)
#                 autogui.keyUp("win")
                
#     except:
#         if porcupine is not None:
#             porcupine.delete()
#         if audio_stream is not None:
#             audio_stream.close()
#         if paud is not None:
#             paud.terminate()



# # find contacts
# def findContact(query):
    
#     words_to_remove = [ASSISTANT_NAME, 'make', 'a', 'to', 'phone', 'call', 'send', 'message', 'wahtsapp', 'video']
#     query = remove_words(query, words_to_remove)

#     try:
#         query = query.strip().lower()
#         cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + query + '%', query + '%'))
#         results = cursor.fetchall()
#         print(results[0][0])
#         mobile_number_str = str(results[0][0])

#         if not mobile_number_str.startswith('+91'):
#             mobile_number_str = '+91' + mobile_number_str

#         return mobile_number_str, query
#     except:
#         speak('not exist in contacts')
#         return 0, 0
    
# def whatsApp(mobile_no, message, flag, name):
    

#     if flag == 'message':
#         target_tab = 12
#         jarvis_message = "message send successfully to "+name

#     elif flag == 'call':
#         target_tab = 7
#         message = ''
#         jarvis_message = "calling to "+name

#     else:
#         target_tab = 6
#         message = ''
#         jarvis_message = "staring video call with "+name


#     # Encode the message for URL
#     encoded_message = quote(message)
#     print(encoded_message)
#     # Construct the URL
#     whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"

#     # Construct the full command
#     full_command = f'start "" "{whatsapp_url}"'

#     # Open WhatsApp with the constructed URL using cmd.exe
#     subprocess.run(full_command, shell=True)
#     time.sleep(5)
#     subprocess.run(full_command, shell=True)
    
#     pyautogui.hotkey('ctrl', 'f')

#     for i in range(1, target_tab):
#         pyautogui.hotkey('tab')

#     pyautogui.hotkey('enter')
#     speak(jarvis_message)

# # chat bot 
# def chatBot(query):
#     user_input = query.lower()
#     chatbot = hugchat.ChatBot(cookie_path="engine\cookies.json")
#     id = chatbot.new_conversation()
#     chatbot.change_conversation(id)
#     response =  chatbot.chat(user_input)
#     print(response)
#     speak(response)
#     return response

# # android automation

# def makeCall(name, mobileNo):
#     mobileNo =mobileNo.replace(" ", "")
#     speak("Calling "+name)
#     command = 'adb shell am start -a android.intent.action.CALL -d tel:'+mobileNo
#     os.system(command)


# # to send message
# def sendMessage(message, mobileNo, name):
#     from engine.helper import replace_spaces_with_percent_s, goback, keyEvent, tapEvents, adbInput
#     message = replace_spaces_with_percent_s(message)
#     mobileNo = replace_spaces_with_percent_s(mobileNo)
#     speak("sending message")
#     goback(4)
#     time.sleep(1)
#     keyEvent(3)
#     # open sms app
#     tapEvents(136, 2220)
#     #start chat
#     tapEvents(819, 2192)
#     # search mobile no
#     adbInput(mobileNo)
#     #tap on name
#     tapEvents(601, 574)
#     # tap on input
#     tapEvents(390, 2270)
#     #message
#     adbInput(message)
#     #send
#     tapEvents(957, 1397)
#     speak("message send successfully to "+name)









# import os
# from pipes import quote
# import re
# import sqlite3
# import struct
# import subprocess
# import time
# import webbrowser
# from playsound import playsound
# import eel
# import pyaudio
# import pyautogui
# from engine.command import speak
# from engine.config import ASSISTANT_NAME
# import pywhatkit as kit
# import pvporcupine
# from hugchat import hugchat
# from engine.helper import extract_yt_term, remove_words

# con = sqlite3.connect("jarvis.db")
# cursor = con.cursor()


# @eel.expose
# def playAssistantSound():
#     music_dir = "www/assets/audio/start_sound.mp3"
#     playsound(music_dir)


# def openCommand(query):
#     query = query.replace(ASSISTANT_NAME, "")
#     query = query.replace("open", "")
#     query = query.lower().strip()

#     if query != "":
#         try:
#             cursor.execute('SELECT path FROM sys_command WHERE name IN (?)', (query,))
#             results = cursor.fetchall()

#             if len(results) != 0:
#                 speak("Opening " + query)
#                 os.system(f'open "{results[0][0]}"')  # macOS alternative to os.startfile

#             else:
#                 cursor.execute('SELECT url FROM web_command WHERE name IN (?)', (query,))
#                 results = cursor.fetchall()

#                 if len(results) != 0:
#                     speak("Opening " + query)
#                     webbrowser.open(results[0][0])
#                 else:
#                     speak("Opening " + query)
#                     try:
#                         os.system(f'open "{query}"')
#                     except:
#                         speak("not found")
#         except:
#             speak("something went wrong")


# def PlayYoutube(query):
#     search_term = extract_yt_term(query)
#     speak("Playing " + search_term + " on YouTube")
#     kit.playonyt(search_term)


# def hotword():
#     porcupine = None
#     paud = None
#     audio_stream = None
#     try:
#         porcupine = pvporcupine.create(keywords=["jarvis", "alexa"])
#         paud = pyaudio.PyAudio()
#         audio_stream = paud.open(rate=porcupine.sample_rate, channels=1,
#                                  format=pyaudio.paInt16, input=True,
#                                  frames_per_buffer=porcupine.frame_length)

#         while True:
#             keyword = audio_stream.read(porcupine.frame_length)
#             keyword = struct.unpack_from("h" * porcupine.frame_length, keyword)
#             keyword_index = porcupine.process(keyword)

#             if keyword_index >= 0:
#                 print("hotword detected")
#                 pyautogui.press("command")   # Mac alternative to Win+J
#                 time.sleep(2)

#     except:
#         if porcupine is not None:
#             porcupine.delete()
#         if audio_stream is not None:
#             audio_stream.close()
#         if paud is not None:
#             paud.terminate()


# def findContact(query):
#     words_to_remove = [ASSISTANT_NAME, 'make', 'a', 'to', 'phone', 'call',
#                        'send', 'message', 'wahtsapp', 'video']
#     query = remove_words(query, words_to_remove)

#     try:
#         query = query.strip().lower()
#         cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?",
#                        ('%' + query + '%', query + '%'))
#         results = cursor.fetchall()
#         print(results[0][0])
#         mobile_number_str = str(results[0][0])

#         if not mobile_number_str.startswith('+91'):
#             mobile_number_str = '+91' + mobile_number_str

#         return mobile_number_str, query
#     except:
#         speak('not exist in contacts')
#         return 0, 0


# def whatsApp(mobile_no, message, flag, name):

#     if flag == 'message':
#         target_tab = 12
#         jarvis_message = "message sent successfully to " + name
#     elif flag == 'call':
#         target_tab = 7
#         message = ''
#         jarvis_message = "calling " + name
#     else:
#         target_tab = 6
#         message = ''
#         jarvis_message = "starting video call with " + name

#     encoded_message = quote(message)
#     whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"
#     subprocess.run(f'open "{whatsapp_url}"', shell=True)

#     time.sleep(5)
#     pyautogui.hotkey('command', 'f')
#     for i in range(1, target_tab):
#         pyautogui.hotkey('tab')

#     pyautogui.hotkey('enter')
#     speak(jarvis_message)

# # -----------------------------
# # CHATBOT (OFFLINE)
# # -----------------------------
# # -----------------------------
# # CHATBOT (OFFLINE + ONLINE HYBRID)
# # -----------------------------
# def chatBot(query):
#     query = query.lower()
#     response = None

#     # -------- OFFLINE RESPONSES --------
#     if "your name" in query:
#         response = "I am Jarvis, your personal AI assistant."
#     elif "how are you" in query:
#         response = "I am working perfectly. How can I help you?"
#     elif "who created you" in query or "developer" in query:
#         response = "I was created by my developer."
#     elif "hello" in query or "hi" in query:
#         response = "Hello! Nice to talk with you."
#     elif "time" in query:
#         current_time = time.strftime("%I:%M %p")
#         response = f"The time is {current_time}."
#     elif "date" in query:
#         today = time.strftime("%A, %d %B %Y")
#         response = f"Today's date is {today}."

#     # ---- If offline did not match, try ONLINE AI ----
#     if response is None:
#         try:
#             from hugchat import hugchat
#             chatbot = hugchat.ChatBot(cookie_path="engine/cookies.json")   # <-- must exist
#             id = chatbot.new_conversation()
#             chatbot.change_conversation(id)
#             response = chatbot.chat(query)
#         except Exception as e:
#             print("Online chatbot error:", e)
#             response = "I'm unable to fetch online information right now."
            
# def chatBot(query):
#     query = query.lower()
#     bot = hugchat.ChatBot(cookie_path="engine/cookies.json")   # macOS uses forward slashes
#     conversation_id = bot.new_conversation()
#     bot.change_conversation(conversation_id)
#     response = bot.chat(query)

#     print(response)
#     speak(response)
#     return response








import os
from pipes import quote
import sqlite3
import struct
import subprocess
import time
import webbrowser
from playsound import playsound
import eel
import pyaudio
import pyautogui
import pywhatkit as kit
import pvporcupine

from engine.command import speak
from engine.config import ASSISTANT_NAME
from engine.helper import extract_yt_term, remove_words

con = sqlite3.connect("jarvis.db")
cursor = con.cursor()


# ------------------------------------
# START SOUND
# ------------------------------------
@eel.expose
def playAssistantSound():
    music_dir = "www/assets/audio/start_sound.mp3"
    playsound(music_dir)


# ------------------------------------
# OPEN SOFTWARE / URL
# ------------------------------------
def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "")
    query = query.replace("open", "").strip().lower()

    if query == "":
        speak("Which app?")
        return

    try:
        cursor.execute('SELECT path FROM sys_command WHERE name IN (?)', (query,))
        results = cursor.fetchall()

        if len(results) != 0:
            speak("Opening " + query)
            os.system(f'open "{results[0][0]}"')
            return

        cursor.execute('SELECT url FROM web_command WHERE name IN (?)', (query,))
        results = cursor.fetchall()

        if len(results) != 0:
            speak("Opening " + query)
            webbrowser.open(results[0][0])
            return

        speak("Opening " + query)
        os.system(f'open "{query}"')
    except:
        speak("Something went wrong while opening.")


# ------------------------------------
# YOUTUBE MUSIC / VIDEO
# ------------------------------------
def PlayYoutube(query):
    search_term = extract_yt_term(query)

    # If extract function returns None, build manually
    if not search_term or search_term.strip() == "":
        search_term = query.lower()
        search_term = (
            search_term.replace("jarvis", "")
                       .replace("play", "")
                       .replace("music", "")
                       .replace("song", "")
                       .replace("songs", "")
                       .replace("on youtube", "")
                       .strip()
        )

    if search_term == "":
        speak("Please tell which music to play.")
        return

    speak("Playing " + search_term + " on YouTube")
    kit.playonyt(search_term)


# ------------------------------------
# HOTWORD DETECTION
# ------------------------------------
def hotword():
    porcupine = None
    paud = None
    audio_stream = None
    try:
        porcupine = pvporcupine.create(keywords=["jarvis", "alexa"])
        paud = pyaudio.PyAudio()
        audio_stream = paud.open(
            rate=porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=porcupine.frame_length
        )

        while True:
            keyword = audio_stream.read(porcupine.frame_length)
            keyword = struct.unpack_from("h" * porcupine.frame_length, keyword)
            keyword_index = porcupine.process(keyword)

            if keyword_index >= 0:
                print("Hotword detected")
                pyautogui.press("command")
                time.sleep(2)

    except:
        if porcupine is not None:
            porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
        if paud is not None:
            paud.terminate()


# ------------------------------------
# CONTACT SEARCH
# ------------------------------------
def findContact(query):
    words_to_remove = [ASSISTANT_NAME, 'make', 'a', 'to', 'phone', 'call',
                       'send', 'message', 'wahtsapp', 'video']
    query = remove_words(query, words_to_remove).strip().lower()

    try:
        cursor.execute(
            "SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?",
            ('%' + query + '%', query + '%')
        )
        results = cursor.fetchall()

        if len(results) == 0:
            speak('Contact not found')
            return 0, 0

        mobile_number = str(results[0][0])
        if not mobile_number.startswith('+91'):
            mobile_number = '+91' + mobile_number

        return mobile_number, query
    except:
        speak("Error while finding contact")
        return 0, 0


# ------------------------------------
# WHATSAPP AUTOMATION
# ------------------------------------
def whatsApp(mobile_no, message, flag, name):
    if flag == 'message':
        target_tab = 12
        jarvis_message = "message sent successfully to " + name
    elif flag == 'call':
        target_tab = 7
        message = ''
        jarvis_message = "calling " + name
    else:
        target_tab = 6
        message = ''
        jarvis_message = "starting video call with " + name

    encoded_message = quote(message)
    whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"

    subprocess.run(f'open "{whatsapp_url}"', shell=True)
    time.sleep(5)

    pyautogui.hotkey('command', 'f')
    for i in range(1, target_tab):
        pyautogui.hotkey('tab')

    pyautogui.hotkey('enter')
    speak(jarvis_message)


# ------------------------------------
# CHATBOT (OFFLINE + ONLINE HYBRID)
# ------------------------------------
def chatBot(query):
    query = query.lower()
    response = None

    # 🔹 OFFLINE Responses
    offline = {
        "your name": "I am Jarvis, your personal AI assistant.",
        "how are you": "I am working perfectly. How can I assist you?",
        "who created you": "I was created by my developer.",
        "developer": "My developer created me with love and code.",
        "hello": "Hello! Nice to talk with you.",
        "hi": "Hi! How can I help you?",
        "time": f"The time is {time.strftime('%I:%M %p')}.",
        "date": f"Today's date is {time.strftime('%A, %d %B %Y')}."
    }

    for key in offline.keys():
        if key in query:
            response = offline[key]
            break

    # 🔹 ONLINE AI fallback
    if response is None:
        try:
            from hugchat import hugchat
            chatbot = hugchat.ChatBot(cookie_path="engine/cookies.json")
            chat_id = chatbot.new_conversation()
            chatbot.change_conversation(chat_id)
            response = chatbot.chat(query)

            # Clean unwanted default model intro
            if "I'm not Jarvis" in response:
                response = "I am Jarvis, your personal AI assistant."

        except Exception as e:
            print("Online chatbot error:", e)
            response = "I'm unable to fetch online information right now."

    speak(response)
    return response
