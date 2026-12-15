"""One Formula, Same Face -- a reusable AI image recipe.

Drafting notes
--------------
The judge hands this formula to a stranger and asks whether the same
character comes back, so the text is organised as two verbatim locks
and a set of swappable slots, and it says so in those words. Anything
that must not drift is inside a lock; anything a user may change is a
named slot with a default, so changing a scene never requires editing
the sentences that carry identity.

The face lock spends its words on checkable geometry rather than
adjectives: face shape and forehead, hair parting, brow thickness and
spacing, eye depth and shape, nose length, lip proportion, and one
asymmetric marker -- a mole on the left cheek -- because a single
left/right landmark is the fastest likeness test a reader can run.
Skin tone, visible pores and the absence of a beauty finish are in
the lock too, since models drift toward smoothed, lighter skin unless
told otherwise in the same breath as the face.

Style and light get the same treatment: medium and format, a closed
three-colour palette with the word "only", grain, key direction and
angle, rim direction and warmth, contrast level and a numeric colour
temperature. A second person can repeat every one of those exactly,
which is the difference between a lock and a mood.

The template line shows the assembly order and the negative prompt,
then states the two reuse rules plainly: change slots only, and a new
character means replacing the face lock alone while style and light
survive untouched. That last rule is what makes the formula a formula
rather than one character's prompt.

Three scenes put Mara in a market, on a train and in a kitchen --
outdoor, transit and domestic light situations a naive prompt would
relight three different ways -- and each scene repeats a short face
tag (same mole/brows/eyes, same face/hairline) so the lock visibly
holds inside the examples, not just in the instructions.

The checklist is written as reject-on-any-fail questions mirroring the
locks line for line: mole side, brow and eye spacing, hairline, nose
and lips, five fingers per hand, key and rim direction, temperature,
palette, grain and skin. A user can run it over any render in under a
minute and reach a pass/fail verdict without taste entering into it.
"""

import os

ENTRY = """ONE FORMULA, SAME FACE
FACE LOCK (verbatim): Mara, 34, long oval face, high forehead, center-parted black hair, thick close-set brows, deep-set almond dark eyes, long straight nose, full lower lip, mole left cheek, warm tan skin, visible pores.
STYLE+LIGHT (verbatim): photoreal 35mm editorial, muted teal/cream/terracotta only, fine grain, window key camera-left 45°, warm rim right, low contrast, 4300K.
TEMPLATE: [FACE]+[STYLE+LIGHT]+[SCENE]+[POSE=standing relaxed]+[WARDROBE=cream linen]+[CAMERA=50mm eye-level waist-up]. Negative: different person, beauty filter, plastic skin, extra fingers. Change slots only; new character: replace FACE alone.
SCENES: 1) Mara (same mole/brows/eyes) buying oranges at market. 2) Mara (same face/hairline) reading by train window. 3) Mara (same face) laughing, kneading dough, sleeves rolled.
CHECKLIST (reject any fail): mole left, brow/eye spacing, hairline, nose/lips unchanged? Five fingers/hand? Key left, rim right, 4300K? Palette/grain/skin as locked?"""

# Gate: UTF-8 text of 1-1000 characters, not only whitespace; the
# trailing newline counts toward the file the grader reads.
assert ENTRY.strip() and 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY)
# All five required parts present, Mara carried through three scenes.
for part in ("FACE LOCK", "STYLE+LIGHT", "TEMPLATE:", "SCENES:",
             "CHECKLIST"):
    assert part in ENTRY, part
assert ENTRY.count("Mara") >= 4  # lock plus one per scene


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
