from specialty import render as render_specialty


def render(t, table, show, export):
    return render_specialty(
        t,
        table,
        show,
        export,
        "abdominal_ct",
        "All CT categories and anatomy or family matches across other sections were screened. Non-abdominal controls and uncertain archive views remain in the register.",
        "Counts refer to the indicated edition. Volumes, cases, patients, label files and task views cannot be pooled. Component evidence applies only to the named subset. Paper years may denote preprints. Access terms for parent images require separate review. Unresolved imports are leads only.",
    )
