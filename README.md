# CopingLens Research Studio

**CopingLens Research Studio** is a psychology × AI × HCI research prototype for explainable analysis of stress reflection texts.

It is designed to demonstrate interdisciplinary competence: psychological theory, human-centered AI, interpretable text analysis, digital mental health ethics, and research translation.

## What it does

The system analyzes one or more reflection entries and outputs:

- Stressor classification
- Cognitive appraisal pattern
- Coping strategy
- Emotion signal
- Social support need
- Self-regulation indicator
- Evidence keywords and confidence
- Temporal trajectory across entries
- Mechanism map linking situation → appraisal → coping → emotion
- Design implications for digital mental health support
- A generated research-style summary report

## Why this is deeper than a simple demo

Many AI demos only produce a label. This project treats text analysis as a research workflow:

1. **Theory operationalization**  
   It translates constructs from stress and coping theory, cognitive appraisal, social support, and digital mental health into computable dimensions.

2. **Explainable AI logic**  
   Every classification is accompanied by evidence words and confidence scores. The goal is auditable interpretation rather than black-box prediction.

3. **HCI translation**  
   Outputs are connected to design implications, such as what kind of support interface may fit a user’s current reflection pattern.

4. **Ethical boundary**  
   The project explicitly avoids diagnosis and clinical triage. It is positioned as a structured reflection and research prototyping tool.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open:

```text
http://127.0.0.1:7863
```

## Input format

Paste multiple reflection entries separated by blank lines.

Example:

```text
最近我在准备申请，担心自己方向不够清楚，也不知道是否能获得推荐信。我有点焦虑，所以开始整理材料并向老师请教。

今天我继续修改项目，虽然一开始报错很多，但我一步步检查依赖和端口，最后跑通了 demo。
```

## Project structure

```text
app.py
src/
  analyzer.py
  theory.py
  report.py
  visualization.py
examples/
  sample_reflections.txt
docs/
  theoretical_framework.md
  coding_schema.md
  human_ai_design.md
  ethical_boundary.md
PROJECT_BLURB_CN.md
INTERVIEW_NOTES_CN.md
requirements.txt
```

## Intended use

Suitable for:

- AI/HCI application portfolio
- digital mental health research demonstration
- user study prototype
- research proposal illustration
- explainable psychological text analysis

Not suitable for:

- clinical diagnosis
- suicide risk assessment
- treatment recommendation
- replacing professional mental health support
