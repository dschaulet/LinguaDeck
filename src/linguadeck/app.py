from pathlib import Path

def main():
    inp=Path("input")
    pdf=list(inp.glob("*.pdf"))
    mp3=list(inp.glob("*.mp3"))
    print("LinguaDeck 0.1")
    if len(pdf)!=1 or len(mp3)!=1:
        print(f"PDFs: {len(pdf)} | MP3s: {len(mp3)}")
        print("Coloque exatamente 1 PDF e 1 MP3 na pasta input.")
        return
    print("PDF :",pdf[0].name)
    print("MP3 :",mp3[0].name)
    print("Bootstrap OK.")
