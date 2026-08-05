# Voz — Transcrição de Áudio para Texto

Uma ferramenta local em Python para transcrever arquivos de áudio e vídeo para texto usando o modelo Whisper via `faster-whisper`.

O projeto possui duas formas de uso:

- Um script Python funcional para transcrição via terminal.
- Uma interface web estática e responsiva para demonstrar a experiência do produto.

## Tecnologias

- Python
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- Whisper
- HTML, CSS e JavaScript

## Funcionalidades do script

- Transcreve arquivos de áudio e vídeo para texto.
- Aceita `.opus`, `.mp3`, `.wav`, `.m4a`, `.mp4`, `.ogg`, `.flac` e `.aac`.
- Detecta o idioma e informa a probabilidade identificada.
- Gera texto com marcações de tempo por trecho.
- Usa filtro de atividade de voz para reduzir silêncios longos.
- Otimizado para uso em CPU com `compute_type="int8"`.

## Instalação

```bash
pip install -r requirements.txt
```

## Como transcrever pelo terminal

```bash
python transcrever.py --input "nome-do-arquivo.mp3" --output "transcricao.txt"
```

Também é possível indicar o idioma:

```bash
python transcrever.py --input "nome-do-arquivo.mp3" --language pt
```

Sem o parâmetro `--input`, o script procura arquivos na pasta `audios`. Caso ela não exista, será criada automaticamente.

```bash
python transcrever.py
```

## Interface visual

Abra o arquivo `index.html` diretamente no navegador para ver a interface de portfólio.

Ela permite simular o envio de um arquivo, a configuração da transcrição, o progresso e a visualização do resultado com timestamps. Nesta versão, a interface é demonstrativa: ela ainda não está conectada ao processamento Python.

## Estrutura

```text
python-transcriber/
├── index.html          # interface de demonstração
├── styles.css          # estilos da interface
├── script.js           # interações da interface
├── transcrever.py      # transcrição via terminal
├── requirements.txt
└── README.md
```

## Exemplo de saída

```text
Idioma detectado: pt
Probabilidade: 0.99

[0.00s -> 4.21s] Exemplo de trecho transcrito
[4.21s -> 8.57s] Outro trecho da transcrição
```
