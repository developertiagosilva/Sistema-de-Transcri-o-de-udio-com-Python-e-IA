# Estudo de Desenvolvimento — Sistema de Transcrição de Áudio com Python e IA

## Objetivo do Projeto

Desenvolver uma aplicação em Python capaz de converter arquivos de áudio em texto automaticamente utilizando inteligência artificial localmente.

---

# Tecnologias Utilizadas

* Python
* OpenAI Whisper
* FFmpeg
* Virtual Environment (venv)
* Manipulação de arquivos TXT

---

# Conceitos Estudados

## 1. Ambiente Virtual Python

Foi utilizado `venv` para criar um ambiente isolado do projeto, evitando conflitos entre bibliotecas instaladas globalmente no sistema.

### Comandos utilizados

```bash
python -m venv .venv
```

Ativação no Windows:

```bash
.venv\Scripts\activate
```

---

# 2. Instalação de Dependências

Instalação da biblioteca Whisper:

```bash
pip install openai-whisper
```

Bibliotecas auxiliares:

```bash
pip install torch
```

---

# 3. Integração com FFmpeg

O FFmpeg foi utilizado para permitir que o Whisper realizasse leitura e conversão de arquivos de áudio.

## Problema encontrado

Inicialmente o sistema não conseguia localizar o executável do FFmpeg corretamente.

## Solução aplicada

Foi realizado o mapeamento manual do caminho do FFmpeg dentro do projeto:

```python
import os

os.environ["PATH"] += os.pathsep + r"C:\caminho\ffmpeg\bin"
```

---

# 4. Estrutura Inicial do Projeto

Estrutura utilizada:

```text
PROJETO_CONVERSOR_AUDIO_TEXT/
│
├── .venv/
├── ffmpeg/
├── audio.m4a
├── main.py
└── transcricao.txt
```

---

# 5. Desenvolvimento da Transcrição

Código principal desenvolvido:

```python
import os

os.environ["PATH"] += os.pathsep + r"C:\caminho\ffmpeg\bin"

import whisper

model = whisper.load_model("base")

resultado = model.transcribe("audio.m4a")

texto = resultado["text"]

with open("transcricao.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(texto)
```

---

# 6. Problemas Encontrados Durante o Desenvolvimento

## Arquivo não localizado

Erro:

```text
No such file or directory
```

### Causa

O projeto ainda fazia referência ao arquivo:

```python
video.mp4
```

enquanto o arquivo real era:

```text
audio.m4a
```

### Solução

Correção manual da referência no código.

---

## Conflito entre múltiplos arquivos main.py

Foi identificado mais de um arquivo `main.py` dentro do projeto, causando execução incorreta do script.

### Solução aplicada

Localização dos arquivos com:

```powershell
Get-ChildItem -Recurse -Filter main.py
```

---

# 7. Resultado Final

O sistema conseguiu:

* Ler arquivos de áudio
* Processar áudio com IA
* Converter fala em texto
* Gerar arquivos `.txt`
* Automatizar transcrição localmente

---

# Aprendizados Obtidos

Durante o projeto foram estudados:

* Manipulação de arquivos
* Integração Python + IA
* Configuração de ambiente
* Uso de terminal
* Debugging
* Estruturação de projetos
* Integração com ferramentas externas
* Automação de tarefas

---

# Possíveis Evoluções Futuras

* Interface gráfica com Tkinter
* Interface web com Django
* Upload de arquivos
* Banco de dados PostgreSQL
* Geração automática de legendas
* Exportação PDF
* Resumo automático utilizando IA
* API REST com Django REST Framework

---

# Conclusão

O projeto serviu como estudo prático de integração entre Python, inteligência artificial e automação, permitindo compreender desde configuração de ambiente até resolução de problemas reais de execução e integração de bibliotecas externas.
