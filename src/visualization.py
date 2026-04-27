import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def trajectory_plot(df: pd.DataFrame):
    if df is None or df.empty:
        return px.line(title="No data")
    cols = ["stressor_score", "appraisal_score", "coping_score", "emotion_score", "support_need_score"]
    long = df.melt(id_vars=["entry"], value_vars=cols, var_name="signal", value_name="score")
    fig = px.line(long, x="entry", y="score", color="signal", markers=True,
                  title="Evidence-based Psychological Signal Trajectory")
    fig.update_yaxes(range=[0, 5], title="Evidence Score")
    fig.update_xaxes(dtick=1, title="Entry")
    return fig

def regulation_plot(df: pd.DataFrame):
    if df is None or df.empty:
        return px.line(title="No data")
    fig = px.bar(df, x="entry", y="regulation_index", title="Self-Regulation Index Across Entries")
    fig.update_yaxes(range=[-5, 5], title="Regulation Index")
    fig.update_xaxes(dtick=1, title="Entry")
    return fig

def mechanism_sankey(df: pd.DataFrame):
    if df is None or df.empty:
        return go.Figure()
    # aggregate links across four stages
    labels = []
    links = {}
    stages = ["stressor", "appraisal", "coping", "emotion", "support_need"]
    for stage in stages:
        for val in df[stage].fillna("Unclear").unique():
            node = f"{stage}: {val}"
            if node not in labels:
                labels.append(node)
    label_idx = {l: i for i, l in enumerate(labels)}
    for _, row in df.iterrows():
        for a, b in zip(stages[:-1], stages[1:]):
            source = f"{a}: {row[a]}"
            target = f"{b}: {row[b]}"
            links[(source, target)] = links.get((source, target), 0) + 1

    fig = go.Figure(data=[go.Sankey(
        node=dict(label=labels, pad=15, thickness=15),
        link=dict(
            source=[label_idx[k[0]] for k in links.keys()],
            target=[label_idx[k[1]] for k in links.keys()],
            value=list(links.values())
        )
    )])
    fig.update_layout(title_text="Mechanism Map: Situation → Appraisal → Coping → Emotion → Support Need")
    return fig
