import gradio as gr

from src.analyzer import analyze_text, aggregate_summary
from src.visualization import trajectory_plot, regulation_plot, mechanism_sankey
from src.report import make_markdown_report

DEFAULT_TEXT = """最近我在准备上海创智学院的申请，担心自己方向不够清楚，也不知道是否能获得推荐信。我有点焦虑，所以开始整理材料、询问老师和师兄，并重新规划申请顺序。

今天我继续修改 GitHub 项目，发现运行环境一直报错，心里有些烦躁。但我没有放弃，而是一步步检查依赖、端口和代码缩进，最后终于让项目跑起来了。

我还是会担心未来申请结果，但现在比一开始更清楚自己要准备什么，也知道下一步应该联系谁、补充哪些材料。"""

def run(text):
    df = analyze_text(text)
    report = make_markdown_report(df)
    fig1 = trajectory_plot(df)
    fig2 = regulation_plot(df)
    fig3 = mechanism_sankey(df)

    if df.empty:
        summary = "No valid entry was detected."
    else:
        s = aggregate_summary(df)
        summary = (
            f"Detected {s['n_entries']} entries. "
            f"Dominant pathway: {s['dominant_stressor']} → {s['dominant_appraisal']} → "
            f"{s['dominant_coping']} → {s['dominant_emotion']}. "
            f"Inferred support need: {s['dominant_support_need']}."
        )

    return df, summary, fig1, fig2, fig3, report

with gr.Blocks(title="CopingLens Research Studio") as demo:
    gr.Markdown(
        """
        # CopingLens Research Studio
        **Psychology × AI × HCI prototype for explainable stress-reflection analysis**

        This system analyzes reflection texts through a theory-informed, explainable pipeline:
        **stressor → appraisal → coping → emotion → support need → design implication**.

        It is a research prototype, not a diagnostic tool.
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            text = gr.Textbox(
                label="Reflection entries",
                value=DEFAULT_TEXT,
                lines=16,
                placeholder="Paste multiple entries. Separate entries with blank lines."
            )
            btn = gr.Button("Run theory-informed analysis")
        with gr.Column(scale=1):
            summary = gr.Markdown(label="Executive summary")
            report = gr.Markdown(label="Research-style report")

    table = gr.Dataframe(label="Evidence audit table", wrap=True)

    with gr.Tabs():
        with gr.TabItem("Signal trajectory"):
            fig1 = gr.Plot()
        with gr.TabItem("Self-regulation index"):
            fig2 = gr.Plot()
        with gr.TabItem("Mechanism map"):
            fig3 = gr.Plot()

    btn.click(run, inputs=text, outputs=[table, summary, fig1, fig2, fig3, report])

    gr.Markdown(
        """
        ## Interpretation boundary
        Scores represent visible textual evidence, not clinical severity.  
        This tool is intended for research demonstration, reflection support, and human-centered AI prototyping.
        """
    )

if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7863,
        share=False,
        inbrowser=True
    )
