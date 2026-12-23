"""One-line entry: naming Santa's backup reindeer."""

import os

# Revised: Standby's tragedy is the spotless harness, proof he is always
# ready for a call that has not come in nine hundred Christmas Eves.
LINE = (
    "Meet Standby: ninth reindeer, zero flights, nine centuries on call, "
    "and still polishing a harness nobody has ever let him wear."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
