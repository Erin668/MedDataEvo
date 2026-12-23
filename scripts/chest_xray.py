"""Chest radiography provenance and counting rules."""

from specialty import render as render_specialty

SCOPE = """The screen includes every X-ray Datasets import, a cross-category review of titles, links, anatomy and modality, and secondary checks of mixed collections. It retains uncertain candidates, negative controls and explicitly registered sources. Component counts cannot be assigned to whole archives. The absence of a named chest component in a catalogue is insufficient to rule out incidental radiographs."""

RULES = """Independent sources add records without rewriting the Project Imaging-X snapshot. They are excluded from corrections against that snapshot. Correction rows include normalization and filling unknowns. The release-level register distinguishes original links, component observations and verified fields. A mixed-modality code such as DX does not establish chest anatomy. CT, fluoroscopic tracking, mammography and synthetic images cannot be added to diagnostic radiograph totals. Named sources establish dataset-level reuse, not image or patient identity. The edited time of a mirror is not a release date. Publication years can denote first public preprints. The licence of derived labels does not grant rights to underlying scans. """


def render(t, table, show, export):
    return render_specialty(t, table, show, export, "chest_xray", SCOPE, RULES)
