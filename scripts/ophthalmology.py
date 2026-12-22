"""Ophthalmology review and counting rules."""

from specialty import render as render_specialty


def render(t, table, show, export):
    return render_specialty(
        t,
        table,
        show,
        export,
        "ophthalmology",
        "The scope includes all Fundus Photography and OCT entries, cross-category matches by title, anatomy or condition, and coalesced occurrences of the same records.",
        "Candidate, mixed and component records carry context separately from verified fields. Adjacent material includes eye attributes and cell cultures. The excluded OCT entry images the esophagus.\n\nRead counts at the stated level. A participant may contribute two eyes, repeated visits, multiple volumes and many slices. A mask can encode many structures. ",
    )
