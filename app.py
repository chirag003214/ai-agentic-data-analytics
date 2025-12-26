import gradio as gr
import pandas as pd

from src.graph import build_graph

# Build LangGraph once (cold start)
app = build_graph()

def run(csv_file, query):
    df = pd.read_csv(csv_file.name)

    result = app.invoke({
        "df": df,
        "query": query
    })

    return (
        result.get("insights", ""),
        result.get("critique", ""),
        result.get("confidence", 0.0)
    )

demo = gr.Interface(
    fn=run,
    inputs=[
        gr.File(label="Upload CSV"),
        gr.Textbox(
            label="Query",
            value="What are the key drivers in this dataset?"
        )
    ],
    outputs=[
        gr.Textbox(label="Insights"),
        gr.Textbox(label="Self-Critique"),
        gr.Number(label="Confidence Score")
    ],
    title="AI Agentic Data Analytics",
    description="Dataset-agnostic agentic analytics using LangGraph and local LLMs",
)

demo.launch()
