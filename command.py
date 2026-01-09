import pyttsx3
import speech_recognition as sr
import eel
import time


# ---------- TEXT TO SPEECH ----------
# def speak(text):
#     text = str(text)
#     engine = pyttsx3.init('nsss')               # macOS speech engine
#     voices = engine.getProperty('voices')
#     engine.setProperty('voice', voices[0].id)
#     engine.setProperty('rate', 174)
#     eel.DisplayMessage(text)
#     engine.say(text)
#     eel.receiverText(text)
#     engine.runAndWait()

# def speak(text):
#     text = str(text)
#     engine = pyttsx3.init('nsss')
#     voices = engine.getProperty('voices')
#     engine.setProperty('voice', voices[139].id)   # <-- change here
#     engine.setProperty('rate', 174)
#     eel.DisplayMessage(text)
#     engine.say(text)
#     eel.receiverText(text)
#     engine.runAndWait()

def speak(text):
    text = str(text)
    engine = pyttsx3.init('nsss')

    voices = engine.getProperty('voices')

    # Alexa-style voice = Milena (100)
    engine.setProperty('voice', voices[100].id)

    # Better clarity
    engine.setProperty('rate', 174)   # Not too fast, not too slow
    engine.setProperty('volume', 1.0) # Max volume

    eel.DisplayMessage(text)
    engine.say(text)
    eel.receiverText(text)
    engine.runAndWait()



# def speak(text):
#     text = str(text)
#     engine = pyttsx3.init('nsss')     # macOS voice engine

#     voices = engine.getProperty('voices')

#     # 🔹 Choose a CLEAR natural voice (Male – Daniel)
#     engine.setProperty('voice', voices[139].id)

#     # 🔹 Adjust clarity
#     engine.setProperty('rate', 174)   # Speed slower for clear speech
#     engine.setProperty('volume', 1.0) # Max volume

#     eel.DisplayMessage(text)
#     engine.say(text)
#     eel.receiverText(text)
#     engine.runAndWait()




# ---------- SPEECH TO TEXT ----------
def takecommand():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print('listening....')
            eel.DisplayMessage('listening....')
            r.pause_threshold = 1
            r.adjust_for_ambient_noise(source)

            audio = r.listen(source, timeout=5, phrase_time_limit=8)

        print('recognizing')
        eel.DisplayMessage('recognizing....')
        query = r.recognize_google(audio, language='en-in')
        print(f"user said: {query}")
        eel.DisplayMessage(query)
        time.sleep(2)
        return query.lower()

    except Exception as e:
        print("Speech Error:", e)
        return ""


# ---------- JARVIS MAIN COMMAND HANDLER ----------
@eel.expose
def allCommands(message=1):

    # Take input from mic or UI
    if message == 1:
        query = takecommand()
        eel.senderText(query)
    else:
        query = message
        eel.senderText(query)

    if query == "":
        speak("Sorry, please say again.")
        return

    try:
        # ---------------- OPEN COMMAND ----------------
        if "open" in query:
            from engine.features import openCommand # type: ignore
            openCommand(query)

        # ---------------- YOUTUBE SEARCH ----------------
        elif "on youtube" in query:
            from engine.features import PlayYoutube # type: ignore
            PlayYoutube(query)

        # ---- PLAY MUSIC OR SONGS ----
        elif "play" in query and ("music" in query or "song" in query or "songs" in query):
            from engine.features import PlayYoutube # type: ignore
            PlayYoutube(query)

        # --------------- CONTACT ACTION (SMS / CALL / WHATSAPP) ---------------
        elif "send message" in query or "phone call" in query or "video call" in query:
            from engine.features import findContact, whatsApp, makeCall, sendMessage # type: ignore
            contact_no, name = findContact(query)
            if (contact_no != 0):
                speak("Which mode do you want — WhatsApp or mobile?")
                preferance = takecommand()
                print(preferance)

                if "mobile" in preferance:
                    if "send message" in query or "send sms" in query:
                        speak("what message to send")
                        msg = takecommand()
                        sendMessage(msg, contact_no, name)
                    elif "phone call" in query:
                        makeCall(name, contact_no)
                    else:
                        speak("please try again")

                elif "whatsapp" in preferance:
                    mode = ""
                    if "send message" in query:
                        mode = 'message'
                        speak("what message to send")
                        msg = takecommand()
                    elif "phone call" in query:
                        mode = 'call'
                        msg = ""
                    else:
                        mode = 'video call'
                        msg = ""

                    whatsApp(contact_no, msg, mode, name)

        # ---------------- CHATBOT (OFFLINE + ONLINE HYBRID) -----------------
        else:
            from engine.features import chatBot # type: ignore
            chatBot(query)

    except Exception as e:
        print("Execution Error:", e)

    eel.ShowHood()

