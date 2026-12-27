from gtts import gTTS

speak_text = gTTS("Hello World !")

speak_text.save("Google_Voice.mp3")

if __name__ == "__main__":
    pass
else:
    print("Please Try Again Bug Detected 🐞")