import os

LINE = (
    "You date leftovers like crime evidence, ignore them nine days, "
    "then open me at 2 AM — I'm not a fridge, I'm an accomplice "
    "with a light."
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 139
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    last_error = None
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(
                os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
            ) as fh:
                fh.write(text)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
