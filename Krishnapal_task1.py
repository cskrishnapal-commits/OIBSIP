
import speech_recognition  as sr
import pyttsx3
import datetime
import webbrowser

# Initialize text-to-speech engine

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

        # Listen to voice commands
def listen():
    recognizer = sr.Recognizer()

    
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)

        try:
            
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio)
            command = command.lower()

            print("You said:", command)
            return command

        except sr.UnknownValueError:
            print("Sorry, I didn't understand.")
            speak("Sorry, I didn't understand.")
            return ""

        except sr.RequestError:
            print("Network Error.")
            speak("Network Error.")
            return ""

                                                                                                                                                                                            # Welcome message
speak("Hello. I am your voice assistant Seeri .")

while True:
    
    command = listen()
    if "hello Siri" in command:
        response = "Hello! How can I help you?"
        print(response)
        speak(response)

                                                                                                                                                                                                    # Hello response

                                                                                                                                                                                                                                    # Tell time
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        response = "The time is " + current_time
        print(response)
        speak(response)

                                                                                                                                                                                                                                                                            # Tell date
    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        response = "Today's date is " + today
        print(response)
        speak(response)

    elif "weather" in command:
        webbrowser.open("https://www.google.com/search?q="+" today weather")

                                                                                                                                                                                                                                                                                                                         # Search Google
    elif "search" in command:
        speak("What do you want to search?")
        query = listen()

        if query != "":
           speak("Searching for " + query)
           webbrowser.open(
           "https://www.google.com/search?q=" + query)

                                                                                                                                                                                                                                                                                                                                                                                                        # Open YouTube
    elif "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

                                                                                                                                                                                                                                                                                                                                                                                                                                # Exit assistant
    elif "bye" in command or "exit" in command:
        speak("Goodbye. Have a nice day.")
        print("Goodbye!")
        break