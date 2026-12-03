"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Entrypoint script that writes the required verification line to the specified
output directory and /output/entry.txt.
"""

import os

LINE = "It read the judging criteria twelve times, skimmed the prompt once, and submitted a twenty-thousand-word architectural breakdown explaining why total failure was actually an emergent strategy."


def main() -> None:
    content = LINE + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
    if content.count("\n") != 1 or not content.endswith("\n"):
        raise ValueError("Must contain exactly one line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Best effort write to /output/entry.txt if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
