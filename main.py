import nltk
from newspaper import Article
from gtts import gTTS

nltk.download('punkt_tab')

def article_to_speech(url):
    article = Article(url)
    article.download()
    article.parse()
    article.nlp()

    print(f"Título: {article.title}")
    print("Convirtiendo a audio...")

    tts = gTTS(text=article.text, lang='es', slow=False)
    tts.save("audio.mp3")

    print("Listo! El archivo audio.mp3 fue creado.")

url = input("Ingresá la URL del artículo: ")
article_to_speech(url)