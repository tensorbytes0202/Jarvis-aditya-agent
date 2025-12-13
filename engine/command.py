import pyttsx3
import speech_recognition as sr
import eel
import time

def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 174)
    eel.js_display_message(text)
    engine.say(text)
    eel.receiverText(text)
    engine.runAndWait()

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print('Listening...')
        eel.js_display_message('Listening...')
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, 10, 6)

    try:
        print('Recognizing...')
        eel.js_display_message('Recognizing...')
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        eel.js_display_message(query)
        time.sleep(2)
    except Exception as e:
        print("Could not understand audio.")
        return ""

    return query.lower()

@eel.expose
def allCommands(message=1):
    if message ==1:
        query = takecommand()
        print(query)
        eel.senderText(query)
        
    else:
        query = message 
        eel.senderText(query)   
     
    try:
        
        if "open" in query:
            from engine.features import openCommand
            openCommand(query)
        elif "on youtube" in query:
            from engine.features import PlayYoutube
            PlayYoutube(query)
        #### 10. create whatsapp command in command.py
        
        elif "send message" in query or "phone call" in query or "video call" in query:
            from engine.features import findContact, whatsApp
            flag = ""
            contact_no, name = findContact(query)
            if(contact_no != 0):

                if "send message" in query:
                    flag = 'message'
                    speak("what message to send")
                    query = takecommand()
                    
                elif "phone call" in query:
                    flag = 'call'
                else:
                    flag= 'video call'
                    
                whatsApp(contact_no, query, flag, name)

            
        else:
            print("Not run")
    except:
        print("error")
        