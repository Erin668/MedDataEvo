from specialty import render as render_specialty


def render(t, table, show, export):
    return render_specialty(
        t,
        table,
        show,
        export,
        "brain_mri",
        "Screening covers MR sections and cross-category modality, anatomy and family matches. A candidate is not proof of MRI availability. The unresolved queue includes possible non-brain controls.",
        "Counts retain the source unit and edition. Programme totals, scan sessions, volumes, maps and task views cannot be added. PET views do not establish MRI linkage. The JSONL lists claim IDs and review methods. Indexed excerpts support only the text visible from the cited source. Component entries and downstream studies cannot certify a mirror or a complete release. A protocol describes planned evaluation only. TCIA dates use version 1 timestamps where specified. Limited evidence may establish a name, licence or related publication alone. It does not confirm every MRI series. Clinical specialty uses the catalogue category for brain imaging. The graph includes external analytical views without creating new releases. Paper dates include preprints. ",
    )
