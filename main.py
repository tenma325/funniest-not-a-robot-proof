"""A humanity proof built out of three small public defeats.

Rewritten for the make.fun bounty Funniest "I'm Not a
Robot" Proof Wins, this entry argues its case backwards:
instead of claiming to be human, the speaker confesses
things no automated system would ever need to confess.
Machines sail through captchas on the first attempt, so
failing one nine times is already strong evidence, and
weeping at a traffic light you were ordered to click is
stronger still. The closing defeat is the quietest one,
a fitted sheet that refuses to fold, because ordinary
domestic helplessness is the hardest thing to fake.
"""

from pathlib import Path

ENTRY = "I have failed the captcha nine times, cried at a traffic light I was told to click, and still cannot fold a fitted sheet."


def clauses_split_on_commas(text: str) -> list[str]:
    """Break the confession into its comma-separated clauses.

    Counting clauses is a different lens from searching for
    keywords: the sentence should read as three admissions
    chained together, so splitting on commas and trimming
    each piece shows whether that rhythm really is present
    in the text instead of merely being asserted about it.
    """
    return [piece.strip() for piece in text.split(",") if piece.strip()]


def final_clause_mentions_the_sheet(text: str) -> bool:
    """Check that the last clause is the fitted-sheet defeat.

    Taking the tail clause after the final comma and looking
    for the sheet inside it proves the joke lands where the
    sentence ends, which is where a one-line proof has to
    put its most human, least mechanical failure of all.
    """
    clauses = clauses_split_on_commas(text)
    return bool(clauses) and "fitted sheet" in clauses[-1].lower()


def captcha_failures_are_counted(text: str) -> bool:
    """Confirm the captcha failure carries an explicit number.

    A vague claim of struggling would be easy to dismiss,
    so this helper hunts for the word nine sitting beside
    the word times, the specific tally that turns a generic
    complaint into a witnessed, repeated, human ordeal.
    """
    lowered = text.lower()
    return "nine" in lowered and "times" in lowered and "captcha" in lowered


def tears_are_part_of_the_evidence(text: str) -> bool:
    """Confirm the traffic-light tears survived in the middle.

    Between the captcha tally and the sheet defeat sits the
    emotional beat, crying at an image grid, and checking
    for the word cried keeps that beat from being edited
    out in favour of a colder, more mechanical proof.
    """
    return "cried at a traffic light" in text.lower()


def proof_reads_as_one_breath(text: str) -> bool:
    """Confirm the proof is one sentence of modest word length.

    One full stop and a first-person voice, with a word
    count in the teens or low twenties, keep the entry
    shaped like something blurted at a checkbox, not like
    an essay a model might politely draft about humanity.
    """
    stripped = text.strip()
    return stripped.count(".") == 1 and 15 <= len(stripped.split()) <= 25


def main() -> None:
    clauses = clauses_split_on_commas(ENTRY)
    assert len(clauses) >= 3, clauses
    assert final_clause_mentions_the_sheet(ENTRY), "sheet defeat must close the proof"
    assert captcha_failures_are_counted(ENTRY), "captcha tally must be explicit"
    assert tears_are_part_of_the_evidence(ENTRY), "traffic-light tears must remain"
    assert proof_reads_as_one_breath(ENTRY), "proof must stay one short sentence"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
