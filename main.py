import os
LINE = "The game is delayed again because our open world became so immersive that the QA team moved in, started families, and refuses to file bug reports."
def get_line():
    return LINE
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())
if __name__ == "__main__":
    main()
