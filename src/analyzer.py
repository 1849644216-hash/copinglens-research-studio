import re
from typing import Dict, List, Tuple
import pandas as pd
import numpy as np

from .theory import THEORY_DIMENSIONS, DESIGN_RULES

LEXICON = {
    "stressor": {
        "Future Uncertainty": {
            "future": 1.2, "uncertain": 1.5, "uncertainty": 1.5, "application": 1.0, "admission": 1.2,
            "deadline": 0.8, "choice": 0.8, "未来": 1.2, "不确定": 1.6, "申请": 1.0, "保研": 1.2,
            "直博": 1.2, "夏令营": 1.0, "结果": 1.1, "选择": 0.9, "方向": 0.8, "名额": 1.0, "面试": 1.0
        },
        "Interpersonal Evaluation": {
            "teacher": 1.0, "advisor": 1.2, "reply": 0.8, "recommendation": 1.4, "evaluate": 1.2,
            "impression": 1.0, "老师": 1.0, "导师": 1.3, "师兄": 0.8, "师姐": 0.8, "回复": 0.8,
            "评价": 1.2, "印象": 1.0, "推荐信": 1.5, "套磁": 1.1, "认可": 1.0
        },
        "Workload / Overload": {
            "busy": 1.0, "overload": 1.6, "too much": 1.4, "exhausted": 1.3, "task": 0.8,
            "忙": 1.0, "太多": 1.3, "压力大": 1.4, "截止": 1.1, "材料": 0.8, "赶": 1.0,
            "任务": 0.8, "崩溃": 1.6, "来不及": 1.4
        },
        "Role / Identity Conflict": {
            "fit": 1.2, "identity": 1.2, "background": 1.0, "match": 1.1, "positioning": 1.3,
            "role": 0.9, "匹配": 1.2, "背景": 1.0, "定位": 1.4, "适合": 1.0, "身份": 1.1,
            "交叉": 0.9, "优势": 0.8, "研究方向": 1.0
        },
        "Social Support Need": {
            "help": 1.0, "support": 1.2, "ask": 0.9, "consult": 1.0, "advice": 1.1,
            "guidance": 1.2, "帮助": 1.0, "支持": 1.2, "请教": 1.1, "建议": 1.0,
            "沟通": 0.8, "询问": 0.9, "问问": 0.8, "指导": 1.2
        },
    },
    "appraisal": {
        "Threat Appraisal": {
            "worry": 1.0, "fear": 1.3, "risk": 1.0, "fail": 1.2, "cannot": 0.8,
            "担心": 1.0, "害怕": 1.3, "风险": 1.0, "失败": 1.2, "不行": 0.9, "不够": 0.8,
            "没机会": 1.5, "被拒": 1.4
        },
        "Challenge Appraisal": {
            "try": 0.9, "opportunity": 1.1, "growth": 1.2, "learn": 0.8, "worth": 0.8,
            "尝试": 0.9, "机会": 1.1, "成长": 1.2, "学习": 0.8, "值得": 0.9, "推进": 0.8,
            "进一步": 0.7
        },
        "Loss / Setback Appraisal": {
            "lost": 1.2, "missed": 1.2, "regret": 1.0, "disappointed": 1.2,
            "错过": 1.2, "后悔": 1.0, "失落": 1.2, "遗憾": 1.0, "没了": 1.1, "拒绝": 1.3
        },
        "Ambiguous Appraisal": {
            "unclear": 1.0, "ambiguous": 1.0, "not sure": 1.0, "不清楚": 1.0, "不知道": 1.0,
            "说不准": 1.0, "不好判断": 1.0
        }
    },
    "coping": {
        "Problem-Focused Coping": {
            "plan": 1.0, "organize": 1.2, "prepare": 1.0, "revise": 1.0, "write": 0.8,
            "search": 0.9, "analyze": 1.0, "submit": 1.0, "check": 0.8, "debug": 1.0,
            "整理": 1.2, "准备": 1.0, "修改": 1.0, "分析": 1.0, "搜索": 0.9, "查": 0.7,
            "写": 0.8, "提交": 1.0, "完成": 0.9, "规划": 1.1, "列": 0.8, "梳理": 1.2,
            "检查": 0.8, "运行": 0.7, "解决": 1.1
        },
        "Support-Seeking": {
            "ask": 0.9, "consult": 1.0, "message": 0.9, "email": 0.9, "teacher": 0.7,
            "senior": 0.7, "recommend": 1.0, "请教": 1.0, "询问": 0.9, "联系": 0.9,
            "发邮件": 0.9, "发微信": 0.9, "老师": 0.7, "师兄": 0.7, "师姐": 0.7,
            "推荐": 1.0, "沟通": 0.8
        },
        "Emotion-Focused Coping": {
            "calm": 1.1, "comfort": 1.0, "relax": 1.0, "accept": 0.8, "breathe": 1.0,
            "reframe": 1.2, "安慰": 1.0, "放松": 1.0, "冷静": 1.1, "接受": 0.8,
            "调整心态": 1.3, "缓解": 0.9, "复盘": 0.8
        },
        "Avoidance / Delay": {
            "avoid": 1.2, "delay": 1.2, "procrastinate": 1.4, "escape": 1.3, "ignore": 1.0,
            "拖延": 1.4, "逃避": 1.3, "不想": 0.8, "搁置": 1.0, "回避": 1.2, "摆烂": 1.4
        },
        "Rumination": {
            "overthink": 1.4, "ruminate": 1.5, "keep thinking": 1.2, "can't stop thinking": 1.4,
            "反复想": 1.3, "一直想": 1.1, "纠结": 1.2, "内耗": 1.5, "想太多": 1.3
        },
    },
    "emotion": {
        "Anxiety": {"anxious": 1.3, "worry": 1.1, "nervous": 1.0, "fear": 1.2, "担心": 1.1, "焦虑": 1.5, "紧张": 1.0, "害怕": 1.2, "慌": 1.3, "恐慌": 1.6},
        "Frustration": {"frustrated": 1.3, "annoyed": 1.1, "angry": 1.0, "烦": 1.1, "烦躁": 1.4, "生气": 1.0, "无语": 0.8, "挫败": 1.3},
        "Sadness": {"sad": 1.2, "down": 1.0, "disappointed": 1.2, "失落": 1.2, "难过": 1.3, "沮丧": 1.3, "委屈": 1.0},
        "Hope / Motivation": {"hope": 1.0, "motivated": 1.2, "expect": 0.8, "期待": 1.0, "希望": 1.0, "动力": 1.2, "想认真": 1.1, "值得尝试": 1.1},
        "Relief": {"relieved": 1.2, "better": 0.8, "calm": 1.0, "安心": 1.2, "放心": 1.2, "松了一口气": 1.4, "踏实": 1.1}
    },
    "support_need": {
        "Informational Support": {"advice": 1.0, "strategy": 1.0, "clarify": 1.0, "feedback": 1.0, "建议": 1.0, "策略": 1.0, "怎么做": 1.1, "判断": 0.9, "信息": 0.9, "请教": 0.8},
        "Emotional Support": {"comfort": 1.0, "reassure": 1.0, "encourage": 1.0, "安慰": 1.0, "鼓励": 1.0, "支持我": 1.0, "认可": 0.9, "放心": 0.9},
        "Instrumental Support": {"letter": 1.0, "submit": 0.8, "resource": 0.8, "推荐信": 1.2, "提交": 0.8, "材料": 0.7, "名额": 0.8, "入口": 0.8, "帮我": 1.0},
        "Autonomy Support": {"choice": 1.0, "decide": 1.0, "own": 0.8, "选择": 1.0, "自己决定": 1.2, "自主": 1.1, "不想被": 1.0}
    }
}

INTENSIFIERS = {"非常": 0.6, "特别": 0.6, "很": 0.3, "极其": 0.8, "真的": 0.2, "崩溃": 0.8, "very": 0.3, "extremely": 0.8, "really": 0.2}
NEGATIVE_SELF_EVAL = ["不够", "不行", "没机会", "不匹配", "不优秀", "失败", "被拒", "差"]
ACTION_TERMS = ["整理", "准备", "联系", "询问", "修改", "完成", "提交", "规划", "检查", "解决", "plan", "prepare", "revise", "submit", "solve"]

def split_entries(text: str) -> List[str]:
    text = text.strip()
    if not text:
        return []
    return [p.strip() for p in re.split(r"\n\s*\n|---+", text) if p.strip()]

def score_dimension(text: str, dimension: str):
    lowered = text.lower()
    results = {}
    for label, kws in LEXICON[dimension].items():
        evidence = []
        score = 0.0
        for kw, weight in kws.items():
            if kw.lower() in lowered:
                evidence.append(kw)
                score += weight
        results[label] = {"raw": score, "evidence": evidence}
    return results

def best_label(results):
    ranked = sorted(results.items(), key=lambda x: x[1]["raw"], reverse=True)
    label, data = ranked[0]
    second = ranked[1][1]["raw"] if len(ranked) > 1 else 0
    if data["raw"] <= 0:
        return "Unclear", 0.0, [], "Low"
    margin = data["raw"] - second
    if data["raw"] >= 2.0 and margin >= 0.8:
        conf = "High"
    elif data["raw"] >= 1.0:
        conf = "Medium"
    else:
        conf = "Low"
    return label, data["raw"], data["evidence"][:6], conf

def scaled_score(text, raw, label):
    if label == "Unclear":
        return 0
    intensity_bonus = sum(v for k, v in INTENSIFIERS.items() if k.lower() in text.lower())
    punctuation_bonus = min(0.5, 0.15 * (text.count("!") + text.count("?") + text.count("？")))
    length_bonus = 0.4 if len(text) > 160 else 0.0
    return round(min(5.0, raw + intensity_bonus + punctuation_bonus + length_bonus), 2)

def regulation_index(text, stress_score, coping_score, emotion_score):
    action_count = sum(1 for t in ACTION_TERMS if t.lower() in text.lower())
    neg_count = sum(1 for t in NEGATIVE_SELF_EVAL if t.lower() in text.lower())
    # positive values suggest more visible self-regulation relative to stress/emotion load
    val = coping_score + 0.3 * action_count - 0.35 * stress_score - 0.25 * emotion_score - 0.2 * neg_count
    return round(max(-5, min(5, val)), 2)

def mechanism_note(stressor, appraisal, coping, emotion, support_need):
    return f"Situation signal: {stressor} → Appraisal: {appraisal} → Coping: {coping} → Emotion: {emotion} → Support need: {support_need}"

def design_implication(stressor, coping, support_need):
    exact = DESIGN_RULES.get((stressor, coping))
    if exact:
        return exact
    if support_need == "Informational Support":
        return "Provide decision scaffolds, examples, checklists, and uncertainty-reducing information."
    if support_need == "Emotional Support":
        return "Provide validation, reassurance, and non-judgmental reflection prompts."
    if support_need == "Instrumental Support":
        return "Provide concrete action support, templates, procedural reminders, and resource organization."
    if support_need == "Autonomy Support":
        return "Support self-endorsed choice, compare options without pressuring a single answer."
    return "Provide a low-burden reflection interface that helps users move from ambiguous concern to specific next steps."

def analyze_entry(text: str, idx: int):
    row = {"entry": idx, "text_preview": text[:100] + ("..." if len(text) > 100 else "")}
    for dim in ["stressor", "appraisal", "coping", "emotion", "support_need"]:
        results = score_dimension(text, dim)
        label, raw, evidence, conf = best_label(results)
        score = scaled_score(text, raw, label)
        row[dim] = label
        row[f"{dim}_score"] = score
        row[f"{dim}_evidence"] = "，".join(evidence)
        row[f"{dim}_confidence"] = conf

    row["regulation_index"] = regulation_index(text, row["stressor_score"], row["coping_score"], row["emotion_score"])
    row["mechanism_note"] = mechanism_note(row["stressor"], row["appraisal"], row["coping"], row["emotion"], row["support_need"])
    row["design_implication"] = design_implication(row["stressor"], row["coping"], row["support_need"])
    return row

def analyze_text(text: str) -> pd.DataFrame:
    entries = split_entries(text)
    rows = [analyze_entry(entry, i+1) for i, entry in enumerate(entries)]
    return pd.DataFrame(rows)

def aggregate_summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {}
    return {
        "n_entries": len(df),
        "dominant_stressor": df["stressor"].mode().iloc[0],
        "dominant_appraisal": df["appraisal"].mode().iloc[0],
        "dominant_coping": df["coping"].mode().iloc[0],
        "dominant_emotion": df["emotion"].mode().iloc[0],
        "dominant_support_need": df["support_need"].mode().iloc[0],
        "avg_stress": round(df["stressor_score"].mean(), 2),
        "avg_coping": round(df["coping_score"].mean(), 2),
        "avg_emotion": round(df["emotion_score"].mean(), 2),
        "avg_regulation": round(df["regulation_index"].mean(), 2),
    }
