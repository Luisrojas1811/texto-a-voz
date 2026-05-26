# Texto a Voz

Convierte artículos de internet en archivos de audio MP3.

## ¿Qué hace?

Le das una URL de un artículo, el programa extrae el texto y genera un archivo `audio.mp3` listo para escuchar.

## Tecnologías

- `newspaper3k` — extrae el texto del artículo desde la URL
- `nltk` — procesamiento de lenguaje natural
- `gtts` — convierte el texto a voz usando Google Text-to-Speech
- `lxml_html_clean` — limpieza del HTML del artículo

## Instalación

```bash
pip install nltk newspaper3k gtts lxml_html_clean
```

## Uso

```bash
python main.py
```

Ingresá la URL cuando te la pida. Se va a generar un archivo `audio.mp3` en la misma carpeta.

## Ejemplo

```
Ingresá la URL del artículo: https://es.wikipedia.org/wiki/Inteligencia_artificial
Título: Inteligencia artificial
Convirtiendo a audio...
Listo! El archivo audio.mp3 fue creado.
```
