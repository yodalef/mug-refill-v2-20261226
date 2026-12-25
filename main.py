import os

ENTRY = (
    "3:00 PM. I'm empty, your 4 PM meeting has 47 slides, and the intern "
    "just took the last oat milk. Refill me now and I'll call surviving it leadership."
)
LIMIT = 159


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
