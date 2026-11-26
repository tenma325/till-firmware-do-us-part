"""Till Firmware Do Us Part - a robot's wedding vow.

Written for the make.fun bounty 'Till Firmware Do Us Part' (u-azazex):
one sentence, under 200 characters - a funny, heartfelt vow a robot
says at its own wedding, judged on humour and heart together.

The vow translates the classics into machine terms: clean ports for
devotion, gentle updates for patience, and the one promise every
partner actually wants - never reboot in the middle of a sentence.
Love, for a robot, is mostly good interrupt handling.
"""

from pathlib import Path

ENTRY = (
    "I vow to keep your ports clean, your updates gentle, and to "
    "never reboot in the middle of your sentence."
)


def vow_check(line: str) -> bool:
    """A vow is one sentence that promises specific behaviour.

    Generic devotion compiles poorly; name the ports, name the updates.
    """
    return len(line) < 200 and line.count(".") == 1 and "vow" in line


def main() -> None:
    assert vow_check(ENTRY), "the vow must be a single sentence"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
