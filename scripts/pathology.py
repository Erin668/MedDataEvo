"""Pathology scope, sources and reporting conventions."""

from specialty import render as render_specialty

SCOPE = """The screen covers every Histopathology and Microscopy row. Secondary screening used names, modalities, anatomy, disease terms and TCIA collection tables. It retains negative and uncertain results, including radiology projects with linked tissue resources. A release record can be a task view or a mirror. Counts are record counts, not unique cohorts."""

RULES = """A component-only match verifies a named download, without transferring its counts to the full release. Mixed projects can have separate radiology and pathology populations. Linked cohorts have insufficient evidence for independent pathology samples. Adjacent microscopy tasks are separated from diagnostic datasets. Candidate mirror descriptions and inherited labels remain outside verified fields.

The table at the end groups pathology downloads by source URL. It uses the first identified tissue download row, not every historical version. Counts refer to the source's subjects and images columns. For NLST this is the primary tumor row. A subject may be an animal. A TCIA version 1 date refers to the initial archive version and does not date later additions. Publication dates use the associated study's bibliographic metadata. An annotation count is distinct from an image count.

BCNB numbering follows the organizer's ordered list of feasible tasks. The challenge explicitly names the first task. Counts stay at parent level unless endpoint completeness is documented. The BreakHis magnification table and CBC split arithmetic have internal conflicts. Their disputed totals are withheld. """


def render(t, table, show, export):
    return render_specialty(t, table, show, export, "pathology", SCOPE, RULES)
