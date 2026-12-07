from pathlib import Path

TEXT = 'Watch sunrise over Mount Bromo, swim with turtles in Raja Ampat by noon, then eat sate ayam and warm nasi goreng on a Yogyakarta street as gamelan drifts past — Indonesia packs volcanoes, turquoise seas, and generous people into one journey, so book your flight now.'

def main():
    for out in [Path("/output/entry.txt"), Path("output/entry.txt")]:
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(TEXT, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    main()
