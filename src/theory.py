"""
Theory schema for CopingLens Research Studio.

This module intentionally keeps theory labels explicit and human-readable.
The project is not a black-box classifier; it is a transparent operationalization
of psychological constructs for research prototyping.
"""

THEORY_DIMENSIONS = {
    "stressor": {
        "Future Uncertainty": "Future-oriented ambiguity, application pressure, career uncertainty, or outcome unpredictability.",
        "Interpersonal Evaluation": "Concern about how teachers, peers, advisors, or institutions evaluate the self.",
        "Workload / Overload": "Task accumulation, deadline pressure, or cognitive overload.",
        "Role / Identity Conflict": "Uncertainty about fit, identity, direction, or interdisciplinary positioning.",
        "Social Support Need": "Explicit need for information, emotional support, instrumental help, or guidance."
    },
    "appraisal": {
        "Threat Appraisal": "The situation is construed as potentially harmful, uncontrollable, or self-threatening.",
        "Challenge Appraisal": "The situation is difficult but potentially manageable or growth-oriented.",
        "Loss / Setback Appraisal": "The situation is framed as failure, rejection, loss, or missed opportunity.",
        "Ambiguous Appraisal": "The text indicates uncertainty without a clear threat/challenge/loss pattern."
    },
    "coping": {
        "Problem-Focused Coping": "Planning, organizing, searching, revising, submitting, or taking concrete action.",
        "Support-Seeking": "Asking teachers, peers, seniors, or collaborators for guidance, reassurance, or help.",
        "Emotion-Focused Coping": "Calming, reframing, accepting, or regulating affect.",
        "Avoidance / Delay": "Avoiding, delaying, withdrawing, or postponing action.",
        "Rumination": "Repeated worrying, overthinking, or circular comparison without action."
    },
    "support_need": {
        "Informational Support": "Need for advice, strategy, clarification, or decision feedback.",
        "Emotional Support": "Need for reassurance, validation, comfort, or encouragement.",
        "Instrumental Support": "Need for concrete help, recommendation letters, resources, or procedural assistance.",
        "Autonomy Support": "Need for space to make self-endorsed decisions without excessive pressure."
    }
}

DESIGN_RULES = {
    ("Future Uncertainty", "Problem-Focused Coping"): "Offer planning scaffolds, milestone decomposition, and uncertainty-to-action translation.",
    ("Future Uncertainty", "Rumination"): "Offer ambiguity tolerance prompts and decision checkpoints rather than more information overload.",
    ("Interpersonal Evaluation", "Support-Seeking"): "Provide communication templates, evidence-based self-presentation support, and boundary-sensitive outreach guidance.",
    ("Workload / Overload", "Problem-Focused Coping"): "Provide task prioritization, deadline visualization, and progress feedback.",
    ("Role / Identity Conflict", "Support-Seeking"): "Provide identity mapping, mentor-fit reflection, and interdisciplinary narrative support.",
    ("Social Support Need", "Support-Seeking"): "Distinguish informational, emotional, and instrumental support needs before recommending next steps."
}
