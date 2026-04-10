# Transcrever Audio para Texto

Projeto simples em Python para transcrever audio de videos para texto usando o modelo Whisper via `faster-whisper`.

O script foi configurado para rodar em CPU, com foco em praticidade e boa performance mesmo sem GPU dedicada.

## Tecnologias

- Python
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- Whisper

## O que o projeto faz

- Transcreve o audio de um arquivo de video para texto
- Detecta automaticamente o idioma
- Exibe a probabilidade do idioma detectado
- Gera a transcricao com marcacao de tempo por trecho
- Usa `vad_filter=True` para reduzir silencios longos
- Usa `compute_type="int8"` para otimizar execucao em CPU

## Estrutura do projeto

```text
transcrever/
|- transcrever.py
|- requirements.txt
|- README.md
```


# Instale os pacotes:

```bash
pip install -r requirements.txt
```

## Como executar

```bash
python transcrever.py --input "nome do arquivo.mp4/mp3"  --output "nome do arquivo.txt"
```

## Exemplo de saida

```text
Idioma detectado: pt
Probabilidade: 0.99

[0.00s -> 4.21s] Exemplo de trecho transcrito
[4.21s -> 8.57s] Outro trecho da transcricao
```

# Observações

Para mais detalhes de como o script funciona, leia a documentação do faster-whisper em:

https://pypi.org/project/faster-whisper/0.3.0/
