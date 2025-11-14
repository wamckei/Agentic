import os
import time
import pyaudio
import playsound
from gtts import gTTS
import openai
import speech_recognition as sr


api_key = "****"
lang = 'en'

openai.api_key = api_key

while True:
    def get_audio():
        r = sr.Recognizer()
        with sr.Microphone("<need to figure this out> (device_index = 1)") as source:
            audio = r.listen(source)
            said = ""


            try:
                said = r.recognize_google(audio)
                print(said)

                if "Jarvis" in said:
                    words = said.split()
                    new_string = ' '.join(words[1:])
                    print(new_string) 
                    completion = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=[{"role": "user", "content":said}])
                    text = completion.choices[0].message.content
                    speech = gTTS(text = text, lang=lang, slow=False, tld="com.au")
                    speech.save("welcome1.mp3")
                    playsound.playsound("welcome1.mp3")
                    
            except Exception:
                print("Exception")


        return 
    
    get_audio()