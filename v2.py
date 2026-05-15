import os
import re
from gtts import gTTS

def load_terms(path="terms.txt"):
    """
    """
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def sanitize_filename(term):
    """

    """
    # Remove invalid filesystem chars
    cleaned = re.sub(r'[^\w\s-]', '', term)
    # Collapse whitespace to underscore
    cleaned = re.sub(r'\s+', '_', cleaned).strip()
    return cleaned.lower()

def main():
    output_dir = r"C:\Projects\TTS\output"
    os.makedirs(output_dir, exist_ok=True)

    terms = load_terms("terms.txt")
    mapping_path = os.path.join(output_dir, "mapping.txt")

    with open(mapping_path, "w", encoding="utf-8") as map_file:
        for term in terms:
            # create a safe filename
            base = sanitize_filename(term)
            filename = f"{base}.mp3"
            full_path = os.path.join(output_dir, filename)

            # skip if already exists
            if os.path.exists(full_path):
                print(f"Skipping (exists): {filename}")
            else:
                try:
                    tts = gTTS(text=term, lang="en")
                    tts.save(full_path)
                    print(f"Created: {filename}")
                except Exception as e:
                    print(f"Error generating '{term}': {e}")
                    continue

            # record mapping: original term → actual file
            map_file.write(f"{term}\t{filename}\n")

    print(f"\nAll done! Mapping saved to {mapping_path}")

if __name__ == "__main__":
    main()
