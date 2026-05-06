import random
import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import time
import os


poziomy_slow = {
    "łatwy": ["kot", "pies", "jabłko", "mleko", "słońce"],
    "średni": ["banan", "szkoła", "przyjaciel", "okno", "żółty"],
    "trudny": ["technologia", "uniwersytet", "informacja", "wymowa", "wyobraźnia"]
}

tlumaczenia = {
    "kot": "cat", "pies": "dog", "jabłko": "apple", "mleko": "milk", "słońce": "sun",
    "banan": "banana", "szkoła": "school", "przyjaciel": "friend", "okno": "window", "żółty": "yellow",
    "technologia": "technology", "uniwersytet": "university", "informacja": "information", 
    "wymowa": "pronunciation", "wyobraźnia": "imagination"
}

print("Gra słowna")
print("Dziś sprawdzimy jak dobrze znasz język angielski!")
print("POWODZENIA!!!\n")

poziom = input("Wybierz poziom (łatwy, średni, trudny): ").lower()

if poziom not in poziomy_slow:
    print("Błędny poziom!")
    exit()

zycia = 3
punkty = 0
recognizer = sr.Recognizer()

while zycia > 0:
    if not poziomy_slow[poziom]:
        if poziom == "łatwy":
            poziom = "średni"
            print(f"\n🌟 AWANS: POZIOM ŚREDNI")
        elif poziom == "średni":
            poziom = "trudny"
            print(f"\n🌟 AWANS: POZIOM TRUDNY")
        else:
            print("\n🏆 GRATULACJE! UKOŃCZYŁEŚ GRĘ!")
            break

    slowo_pl = random.choice(poziomy_slow[poziom])
    poziomy_slow[poziom].remove(slowo_pl)
    poprawna_en = tlumaczenia[slowo_pl]

    print(f"\n❤️: {zycia} | ⭐: {punkty}")
    print(f"SŁOWO: {slowo_pl.upper()}")
    
    duration = 5 
    fs = 44100
    print("MÓW TERAZ...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()
    wav.write("temp.wav", fs, recording)

    try:
        with sr.AudioFile("temp.wav") as source:
            audio = recognizer.record(source)
        
        wynik_user = recognizer.recognize_google(audio, language="en-GB").lower()
        print(f"Powiedziałeś: {wynik_user}")

        if wynik_user == poprawna_en:
            print("✅ DOBRZE")
            punkty += 1
        else:
            zycia -= 1
            print(f"❌ BŁĄD! Poprawna odpowiedź: {poprawna_en}")

    except sr.UnknownValueError:
        zycia -= 1
        print("🙄 Nie zrozumiałem. Tracisz życie.")
    except sr.RequestError:
        print("❗ Błąd połączenia.")
        break

    if zycia > 0:
        print("Następne słowo za 3 sekundy...")
        time.sleep(3)

print(f"\nKONIEC GRY! Punkty: {punkty}")
if os.path.exists("temp.wav"):
    os.remove("temp.wav")