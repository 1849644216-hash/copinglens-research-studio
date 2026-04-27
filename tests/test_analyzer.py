from src.analyzer import analyze_text

def test_basic_analysis():
    text = "我有点焦虑，所以开始整理材料并询问老师。"
    df = analyze_text(text)
    assert len(df) == 1
    assert "stressor" in df.columns
    assert "coping" in df.columns
