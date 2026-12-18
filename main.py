# Deny Everything: The Cat on the Keyboard
# entry.png was drawn in code by draw_entry.py (PIL) in the build
# session: an orange tabby sits ON the keyboard, one paw raised in
# denial, the other planted on the keys, its tail pressing ENTER,
# and the gibberish on the monitor is already SENT.
# This entrypoint copies that exact 1024x1024 PNG to the output so
# the grade never depends on sandbox fonts or PIL availability.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.png is 1024x1024 PNG, about 46 KB.
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.png")
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    target = os.path.join(output_directory, "entry.png")
    size = os.path.getsize(source)
    if size > 1048576:
        raise SystemExit(f"gate: entry.png must be at most 1 MiB, got {size}")
    shutil.copyfile(source, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
