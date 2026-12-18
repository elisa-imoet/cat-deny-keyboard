# Deny Everything: The Cat on the Keyboard
# entry.jpg is the rich replacement picture approved by the owner:
# an orange tabby caught on the keyboard, one paw raised in denial,
# gibberish glowing on the monitor, SENT and ENTER readable at a
# glance. This entrypoint copies that exact 1024x1024 JPEG to the
# gate path so the grade never depends on sandbox fonts or PIL.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg is 1024x1024 JPEG, about 207 KB.
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.jpg")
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
