from faster_whisper import WhisperModel
from pathlib import Path
import argparse


AUDIO_EXTENSOES = {".opus", ".mp3", ".wav", ".m4a", ".mp4", ".ogg", ".flac", ".aac"}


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


def listar_arquivos_audio(input_dir: Path):
    return sorted(
        arquivo
        for arquivo in input_dir.iterdir()
        if arquivo.is_file() and arquivo.suffix.lower() in AUDIO_EXTENSOES
    )


def processar_arquivo(input_path: Path, language: str, output_txt: str | None = None):
    destino = output_txt or str(input_path.with_suffix(".txt"))
    segments, info = transcrever_arquivo(str(input_path), language)
    texto_final = formatar_transcricao(segments, info)
    salvar_transcricao(destino, texto_final)
    print(f"Transcricao salva em: {destino}")


def main():
    parser = argparse.ArgumentParser(description="Transcreve audio de video para texto")
    parser.add_argument("--input", default=None, help="Caminho do arquivo de audio ou video")
    parser.add_argument("--input-dir", default="audios", help="Pasta com arquivos para transcrever")
    parser.add_argument("--output", default=None, help="Arquivo de saida")
    parser.add_argument("--language", default="pt", help="Idioma da transcricao")

    args = parser.parse_args()

    try:
        if args.input:
            input_path = Path(args.input)
            if not input_path.exists():
                print(f"Erro: arquivo nao encontrado: {args.input}")
                return
            processar_arquivo(input_path, args.language, args.output)
            return

        input_dir = Path(args.input_dir)
        if not input_dir.exists():
            input_dir.mkdir(parents=True, exist_ok=True)
            print(f"Pasta criada: {input_dir.resolve()}")
            print("Coloque seus arquivos de audio nela e rode o script novamente.")
            return

        arquivos = listar_arquivos_audio(input_dir)
        if not arquivos:
            print(f"Nenhum arquivo de audio encontrado em: {input_dir.resolve()}")
            return

        for arquivo in arquivos:
            print(f"Transcrevendo: {arquivo.name}")
            processar_arquivo(arquivo, args.language)
    except Exception as e:
        print(f"Erro ao transcrever o arquivo: {e}")


if __name__ == "__main__":
    main()
