import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import time

# --- Initialization ---
listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')

if voices:
    engine.setProperty('voice', voices[1].id)


def talk(text):
    engine.say(text)
    engine.runAndWait()


def take_command():
    try:
        with sr.Microphone() as source:
            print('Listening...')
            listener.adjust_for_ambient_noise(source)
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()

            if 'alexa' in command:
                command = command.replace('alexa', '').strip()
                print(f"User command: {command}")
                return command
            else:
                print("Wake word 'alexa' not found. Discarding command.")
                return None

    except sr.UnknownValueError:
        print("Could not understand audio")
        return None
    except sr.RequestError:
        print("Speech recognition service is unavailable")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def run_alexa():
    command = take_command()

    if command is None:
        return

    if command == '':
        talk('Yes, how may I help you?')
        print("Heard wake word, but no command followed.")
        time.sleep(1.5)
        return

    print(f"Processing command: {command}")

    if 'play' in command:
        song = command.replace('play', '').strip()
        if song:
            talk(f'playing {song}')
            pywhatkit.playonyt(song)
        else:
            talk('Please specify what you want me to play.')

    elif 'time' in command:
        time_str = datetime.datetime.now().strftime('%I:%M %p')
        print(f"Responding with time: {time_str}")
        talk('Current time is ' + time_str)
        time.sleep(1.5)

    elif 'who the heck is' in command or 'tell me about' in command:
        person = command.replace('who the heck is', '').replace('tell me about', '').strip()
        try:
            talk(f"Searching Wikipedia for {person}")
            info = wikipedia.summary(person, 2)
            print(info)
            talk(info)

        except wikipedia.exceptions.PageError:
            talk(f"Sorry, I couldn't find any information about {person}.")
        except Exception:
            talk("I ran into an issue searching for that.")
        time.sleep(2)

    elif 'date' in command or 'today is' in command:
        date_str = datetime.datetime.now().strftime('%A, %B %d, %Y')
        talk('Today is ' + date_str)
        print(f"Today is: {date_str}")
        time.sleep(1.5)

    elif 'are you single' in command:
        talk('I am in a relationship with Wi-Fi.')
        time.sleep(1)

    elif 'joke' in command:
        joke = pyjokes.get_joke()
        talk(joke)
        time.sleep(2.5)

    elif 'stop' in command or 'exit' in command:
        talk('Goodbye!')
        return 'exit'

    else:
        talk('I did not understand that command. Please say it again.')
        time.sleep(1)

# --- Main Execution Loop ---
if __name__ == '__main__':
    talk("Hello! I am ready.")
    time.sleep(1.5)
    while True:
        if run_alexa() == 'exit':
            break