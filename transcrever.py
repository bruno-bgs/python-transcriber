from faster_whisper import WhisperModel
from pathlib import Path
import argparse


def transcrever_arquivo(video_path: str, language: str = "pt"):
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segments, info = model.transcribe(
        video_path,
        language=language,
        vad_filter=True,
        word_timestamps=False,
    )
    return segments, info


def formatar_transcricao(segments, info):
    linhas = [
        f"Idioma detectado: {info.language}",
        f"Probabilidade: {info.language_probability:.2f}\n",
    ]

    for segment in segments:
        inicio = f"{segment.start:.2f}"
        fim = f"{segment.end:.2f}"
        texto = segment.text.strip()
        linhas.append(f"[{inicio}s -> {fim}s] {texto}")

    return "\n".join(linhas)


def salvar_transcricao(output_txt: str, conteudo: str):
    Path(output_txt).write_text(conteudo, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Transcreve audio de video para texto")
    parser.add_argument("--input", required=True, help="Caminho do arquivo de video")
    parser.add_argument("--output", default="transcricao.txt", help="Arquivo de saida")
    parser.add_argument("--language", default="pt", help="Idioma da transcricao")

    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"Erro: arquivo nao encontrado: {args.input}")
        return

    try:
        segments, info = transcrever_arquivo(args.input, args.language)
        texto_final = formatar_transcricao(segments, info)
        salvar_transcricao(args.output, texto_final)
        print(f"Transcricao salva em: {args.output}")
    except Exception as e:
        print(f"Erro ao transcrever o arquivo: {e}")


if __name__ == "__main__":
    main()