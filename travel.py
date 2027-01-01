import os
import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content":"You are a witty travel guide."},
        {"role": "user","content":"Suggest one thing to do in Mumbai."}
    ],
)

#print(response.choices[0].message.content)

#gr.Interface(
#    fn=lambda: response.choices[0].message.content,
#    inputs=[],
#    outputs=gr.Markdown(),
#    title="AI Travel Guide"
#).launch()

with gr.Blocks() as demo:
    output = gr.Markdown()

    gr.Button("Show Response").click(
        fn=lambda: response.choices[0].message.content,
        outputs=output
    )

demo.launch()
