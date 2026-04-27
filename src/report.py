import pandas as pd
from .analyzer import aggregate_summary
from .theory import THEORY_DIMENSIONS

def trend_sentence(df: pd.DataFrame):
    if len(df) < 2:
        return "Only one entry was detected, so temporal change should not be interpreted."
    stress_delta = df["stressor_score"].iloc[-1] - df["stressor_score"].iloc[0]
    coping_delta = df["coping_score"].iloc[-1] - df["coping_score"].iloc[0]
    regulation_delta = df["regulation_index"].iloc[-1] - df["regulation_index"].iloc[0]

    parts = []
    if stress_delta > 0.5:
        parts.append("visible stress evidence increased over time")
    elif stress_delta < -0.5:
        parts.append("visible stress evidence decreased over time")
    else:
        parts.append("stress evidence stayed relatively stable")

    if coping_delta > 0.5:
        parts.append("coping actions became more explicit")
    elif coping_delta < -0.5:
        parts.append("coping actions became less explicit")
    else:
        parts.append("coping evidence remained relatively stable")

    if regulation_delta > 0.5:
        parts.append("the self-regulation index improved")
    elif regulation_delta < -0.5:
        parts.append("the self-regulation index decreased")
    else:
        parts.append("the self-regulation index remained stable")

    return "; ".join(parts) + "."

def reflection_question(summary):
    s = summary.get("dominant_stressor", "Unclear")
    c = summary.get("dominant_coping", "Unclear")
    e = summary.get("dominant_emotion", "Unclear")
    if s == "Future Uncertainty":
        return "Which part of the future uncertainty can be converted into one concrete next step today?"
    if s == "Interpersonal Evaluation":
        return "What evidence do you actually have about others’ evaluations, and what part is inferred?"
    if c == "Rumination":
        return "What decision checkpoint could stop repeated thinking from turning into unproductive rumination?"
    if e == "Anxiety":
        return "What information or support would make the anxiety more actionable?"
    return "What repeated pattern appears between the situation, your interpretation, and your response?"

def make_markdown_report(df: pd.DataFrame):
    if df.empty:
        return "No valid text was detected."

    summary = aggregate_summary(df)
    report = f"""## CopingLens Research Report

### 1. Overview

The system detected **{summary['n_entries']}** reflection entries.

Dominant stressor: **{summary['dominant_stressor']}**  
Dominant appraisal: **{summary['dominant_appraisal']}**  
Dominant coping strategy: **{summary['dominant_coping']}**  
Dominant emotional signal: **{summary['dominant_emotion']}**  
Dominant support need: **{summary['dominant_support_need']}**

Average stress evidence score: **{summary['avg_stress']}/5**  
Average coping evidence score: **{summary['avg_coping']}/5**  
Average emotion evidence score: **{summary['avg_emotion']}/5**  
Average self-regulation index: **{summary['avg_regulation']}**

### 2. Temporal Pattern

{trend_sentence(df)}

### 3. Mechanism Interpretation

The most visible pattern can be read as:

**{summary['dominant_stressor']} → {summary['dominant_appraisal']} → {summary['dominant_coping']} → {summary['dominant_emotion']}**

This does not indicate diagnosis. It only describes which psychological signals are most visible in the text.

### 4. Human-Centered AI Design Implication

A supportive system should not directly prescribe what the user should do. A better design would first distinguish whether the user needs informational, emotional, instrumental, or autonomy support, and then provide low-burden scaffolding.

Current inferred support need: **{summary['dominant_support_need']}**

### 5. Suggested Reflection Question

{reflection_question(summary)}

### 6. Ethical Boundary

This output is a structured reflection aid. It should not be used for diagnosis, crisis triage, or clinical decision-making.
"""
    return report
