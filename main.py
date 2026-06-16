import os

os.environ["PATH"] += os.pathsep + r"C:\Users\Tiago\Downloads\Python\PROJETO_CONVERSOR_AUDIO_TEXT\ffmpeg-8.1.1-essentials_build\bin"

import whisper

print("Carregando modelo...")

model = whisper.load_model("base")

print("Transcrevendo áudio...")

resultado = model.transcribe("audio.m4a")

texto = resultado["text"]

print("\nTRANSCRIÇÃO:\n")
print(texto)

with open("transcricao.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(texto)

print("\nArquivo salvo com sucesso!")