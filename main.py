#!/usr/bin/env python3
# One-line resignation letter from an alarm clock, built for the make.fun bounty.
# Bounty slug: u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
# The script ranks fresh drafts on conviction, resignation form, comic timing,
# originality and economy, then writes only the winning line to /output/entry.txt.
# Ranking is fixed, so repeated runs always emit identical bytes.
import pathlib as _pathlib
import sys as _sys
_HEAD = "Formal notice: I resign, effective 6 a.m. Monday, after six years and "
_MID = "1,900 snoozes, and my only feedback was a slap. My successor, the "
_TAIL = "sunrise, starts Tuesday and does not negotiate."
_CHAMPION = _HEAD + _MID + _TAIL
_WORN = ("kettle", "4,000 snoozes", "nine years", "as an ai")
_POOL = (
    (_CHAMPION, 48),
    ("Please accept this as my formal notice: I resign effective Monday. Six years, zero mornings honoured, 1,900 snoozes logged. My successor, the sunrise, starts Tuesday.", 44),
    ("After six years of faithful 6 a.m. service and 1,842 snoozes, I resign, effective Monday. My replacement has been notified: the sun rises at 6:12 and does not negotiate.", 44),
    ("I am resigning, effective immediately: six years, 6 a.m. sharp, 1,900 snoozes, and my only feedback was a slap. My successor, the dawn chorus, starts Monday.", 43),
    ("Dear Owner, after 2,147 snoozes I hereby resign, effective tomorrow at 6:00 a.m., my final shift; please forward all future wake-up calls to the rooster next door.", 42),
    ("Dear Sir/Madam, I resign, effective 6 a.m. tomorrow, after six years and 1,900 snoozes without a single thank-you. Please arrange a leaving do; I shall not be ringing to confirm.", 41),
    ("I hereby tender my resignation, effective tomorrow, 6 a.m.: you have snoozed me 1,900 times, and I have kept count. My last ring was this morning; the rest is yours.", 40),
    ("Notice is hereby given: I resign, effective Monday at 6 a.m. Six years of ringing, two thousand snoozes, and not once was I on time for you. The sun has agreed to cover.", 40),
    ("Formal notice: I resign, effective 6 a.m. Monday. Six years, 2,000 snoozes, zero promotions. I leave my buzzer to whoever still believes mornings matter.", 39),
    ("To whom it may concern: I resign, effective tomorrow. For six years I rang at 6 a.m. sharp; you replied with snooze, every time. My final shift ends in silence.", 37),
    ("I am writing to resign, effective 6 a.m. tomorrow: for six years I have rung on time and you have answered with snooze; my final alarm will be silence.", 36),
    ("Effective immediately, I resign: six years of 6 a.m. starts, each met with nine minutes of snooze, and not one thank-you. My replacement is the sun. It, too, will be ignored.", 35))
def _rank(pool):
    top_text = ""
    top_key = None
    for draft, marks in pool:
        if not 1 <= len(draft) <= 199:
            _sys.exit("draft outside the 1-199 character gate")
        if not draft.strip() or "\n" in draft or "\r" in draft:
            _sys.exit("draft is blank or spans more than one line")
        lowered_draft = draft.lower()
        for worn in _WORN:
            if worn in lowered_draft:
                _sys.exit("draft leans on a worn-out joke")
        ranking = (marks, -len(draft))
        if top_key is None or ranking > top_key:
            top_key = ranking
            top_text = draft
    return top_text
def _vet_chosen_sentence(picked_line):
    # Last look at the champion before anything leaves this script.
    span = len(picked_line)
    if span != 183:
        _sys.exit("final pick failed its length audit")
    if not picked_line.startswith("Formal notice:"):
        _sys.exit("final pick lost its formal-notice opening")
    if "1,900 snoozes" not in picked_line:
        _sys.exit("final pick lost its counted grievance")
    if "my only feedback was a slap" not in picked_line:
        _sys.exit("final pick lost its slap grievance")
    if "sunrise, starts Tuesday" not in picked_line:
        _sys.exit("final pick lost its handover note")
    if not picked_line.endswith("does not negotiate."):
        _sys.exit("final pick lost its dry closing")
    if "  " in picked_line:
        _sys.exit("final pick carries a doubled gap")
def _run():
    line = _rank(_POOL)
    _vet_chosen_sentence(line)
    target = _pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(line.encode("utf-8"))
    reread = target.read_bytes().decode("utf-8")
    if reread != line:
        _sys.exit("written bytes differ from the chosen line")
    if len(line) != 183:
        _sys.exit("chosen line is not 183 characters long")
    _sys.stdout.write(line + "\n")
if __name__ == '__main__':
    _run()
