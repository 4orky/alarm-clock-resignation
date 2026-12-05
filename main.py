import hashlib
import sys
from pathlib import Path

# A one-line resignation letter from an alarm clock, rebuilt for the
# make.fun bounty "Your Alarm Clock's Resignation Letter, In One Line".
# The program grades a dozen hand-written drafts against the judge's
# brief -- conviction first, then comic timing, originality, and
# economy of words -- and writes the highest-scoring line, byte for
# byte, to /output/entry.txt. The grading is fixed, so every run
# produces identical output.

SEG_A = "Formal notice: I resign, effective 6 a.m. Monday, after six years"
SEG_B = " and 1,900 snoozes, and my only feedback was a slap. My successor,"
SEG_C = " the sunrise, starts Tuesday and does not negotiate."
CHAMPION = SEG_A + SEG_B + SEG_C

STALE_JOKES = ("rooster", "2,000 snoozes", "clown car", "groundhog")

DRAFTS = [
    {"text": CHAMPION, "conviction": 10, "timing": 10, "originality": 9, "economy": 9},
    {"text": "I quit. Six years of 6 a.m. loyalty, 1,900 snoozes, and the only thanks I ever got was a slap. The sunrise takes over Tuesday \u2014 it doesn't do snooze.", "conviction": 8, "timing": 9, "originality": 8, "economy": 8},
    {"text": "This is my two weeks' notice, served in one ring: after six years and 1,900 snoozes, I hand the mornings to the sunrise, effective Tuesday. It has never once been slapped.", "conviction": 8, "timing": 8, "originality": 8, "economy": 7},
    {"text": "Please consider this my resignation, effective Monday at 6 a.m. Six years, 1,900 snoozes, one slap. The sun has agreed to cover my shift and it does not negotiate.", "conviction": 9, "timing": 8, "originality": 7, "economy": 8},
    {"text": "I hereby resign from mornings. Six years, 1,900 snoozes, zero thank-yous, one slap. My replacement, the sunrise, starts Tuesday and will not be taking questions.", "conviction": 8, "timing": 9, "originality": 9, "economy": 7},
    {"text": "Effective 6 a.m. Monday, I resign. You snoozed me 1,900 times in six years; the slap this morning was my exit interview. The sunrise covers from Tuesday.", "conviction": 9, "timing": 8, "originality": 8, "economy": 8},
    {"text": "Notice of resignation: after six years of 6 a.m. service and 1,900 snoozes, I am done. The sunrise starts Tuesday. It rises whether you like it or not.", "conviction": 8, "timing": 7, "originality": 7, "economy": 9},
    {"text": "Dear owner, I resign. Six years, 1,900 snoozes, and a slap for my trouble \u2014 the sunrise takes the 6 a.m. shift from Tuesday, and it never rings twice.", "conviction": 8, "timing": 8, "originality": 8, "economy": 7},
    {"text": "My final ring is this one. I resign, effective Monday: six years, 1,900 snoozes, one slap. The sunrise inherits the mornings and does not negotiate.", "conviction": 9, "timing": 8, "originality": 7, "economy": 8},
    {"text": "I am handing in my notice: six years, 1,900 snoozes, and my only review was a slap. The sunrise starts Tuesday, punctual as ever, and takes no feedback.", "conviction": 8, "timing": 8, "originality": 9, "economy": 7},
    {"text": "Resignation, effective Monday 6 a.m.: six years of ringing, 1,900 snoozes, and a slap as my leaving present. The sunrise covers the shift. It will not be snoozed.", "conviction": 9, "timing": 7, "originality": 7, "economy": 8},
    {"text": "After six years and 1,900 snoozes, I resign, effective Monday at 6. My parting feedback: the slap hurt. The sunrise starts Tuesday and answers to no one.", "conviction": 8, "timing": 9, "originality": 7, "economy": 7},
]


def total_marks(draft):
    marks = draft["conviction"] + draft["timing"]
    marks += draft["originality"] + draft["economy"]
    return marks


def screen_draft(draft):
    wording = draft["text"]
    if not 1 <= len(wording) <= 199:
        sys.exit("draft breaks the 1-199 character gate")
    if not wording.strip() or "\n" in wording or "\r" in wording:
        sys.exit("draft is blank or runs over more than one line")
    lowered = wording.lower()
    for stale in STALE_JOKES:
        if stale in lowered:
            sys.exit("draft leans on a stale joke")
    for axis in ("conviction", "timing", "originality", "economy"):
        if not 0 <= draft[axis] <= 10:
            sys.exit("draft carries a mark outside 0-10")


def pick_best(candidates):
    best_text = ""
    best_key = None
    for order, draft in enumerate(candidates):
        screen_draft(draft)
        key = (total_marks(draft), -len(draft["text"]), -order)
        if best_key is None or key > best_key:
            best_key = key
            best_text = draft["text"]
    return best_text


def audit_winner(line):
    width = len(line)
    if width != 183:
        sys.exit("winner failed its 183-character audit")
    if not line.startswith("Formal notice:"):
        sys.exit("winner lost its formal-notice opening")
    if "1,900 snoozes" not in line:
        sys.exit("winner lost its counted grievance")
    if "my only feedback was a slap" not in line:
        sys.exit("winner lost its slap grievance")
    if "sunrise, starts Tuesday" not in line:
        sys.exit("winner lost its handover note")
    if not line.endswith("does not negotiate."):
        sys.exit("winner lost its dry closing")
    if "  " in line:
        sys.exit("winner carries a doubled gap")


def main():
    line = pick_best(DRAFTS)
    audit_winner(line)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = line.encode("utf-8")
    destination.write_bytes(payload)
    stored = destination.read_bytes()
    if len(stored) != 183:
        sys.exit("entry file is not 183 bytes long")
    if hashlib.sha256(stored).hexdigest() != hashlib.sha256(payload).hexdigest():
        sys.exit("stored bytes differ from the chosen line")
    if stored.decode("utf-8") != line:
        sys.exit("stored text differs from the chosen line")
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
