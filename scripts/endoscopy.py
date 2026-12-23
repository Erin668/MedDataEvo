"""Review endoscopic views, paired inputs and clinical video exclusions."""

from specialty import render as render_specialty

SCOPE = """All Endoscopy and Video Datasets imports are included. A second pass screened names, links, modalities, anatomy and procedures across other categories. It includes capsule frames, preoperative inputs and negative controls. Ordinary external footage, colposcopy, microscopy and virtual CT colonography alone are outside scope. Mixed archives without stream-level documentation remain uncertain."""

RULES = """An endoscopic stream can be flexible, capsule-based, laparoscopic, robotic or fetoscopic. Simulation and paired inputs are marked separately. A task view is a scoped objective, not a new cohort. Counts for patients, sessions, clips, frames, masks and questions are not interchangeable. A still export does not establish the length of a recording. Related views across upstream sections are retained. Challenge years, announcement years and paper dates are not used as proxies for deposit dates. For exclusions the imported description can establish scope without authenticating a release. """


def render(t, table, show, export):
    return render_specialty(t, table, show, export, "endoscopy", SCOPE, RULES)
