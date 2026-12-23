"""Thoracic CT review."""

from specialty import render as render_specialty


def render(t, table, show, export):
    return render_specialty(
        t,
        table,
        show,
        export,
        "chest_ct",
        "Both CT categories were screened in full. Cross-category title, link and anatomy screening includes PET, pathology and radiographic views, nonclinical controls and unresolved candidates.",
        "CT, CT angiography, time-resolved acquisitions and hybrid PET/CT have distinct sample units. Collection totals include all modalities unless scoped. TCIA release years refer to the archived version 1 update. File licences apply to the described payload. No user-level, patient-level or image-level deduplication across archives is inferred. Unresolved imported links are leads only. The graph uses one anchor for repeated trial views.",
    )
