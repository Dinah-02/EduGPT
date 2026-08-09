"""Launch the EduGPT Gradio application."""

import os
from pathlib import Path

import gradio as gr
from dotenv import load_dotenv

from generating_syllabus import generate_syllabus
from teaching_agent import teaching_agent

load_dotenv(Path(__file__).resolve().parents[1] / ".env")


def build_plan(topic: str, difficulty: str, goals: str) -> str:
    if not topic.strip():
        return "Please enter a topic first."
    syllabus = generate_syllabus(topic, difficulty, goals)
    teaching_agent.seed_agent(syllabus, topic, difficulty)
    return syllabus


def respond(message: str, history: list):
    if not teaching_agent.syllabus:
        history = history or []
        history.append({"role": "assistant", "content": "Build a learning plan first, then start the instructor chat."})
        return "", history
    teaching_agent.human_step(message)
    answer = teaching_agent.instructor_step()
    history = history or []
    history.extend([
        {"role": "user", "content": message},
        {"role": "assistant", "content": answer},
    ])
    return "", history


with gr.Blocks(title="EduGPT | Personalized Learning Assistant") as demo:
    gr.Markdown(
        "# EduGPT\n"
        "### AI-powered personalized learning assistant\n"
        "Generate a structured learning plan and learn interactively with an AI instructor."
    )

    with gr.Tab("1. Build Learning Plan"):
        topic = gr.Textbox(label="What do you want to learn?", placeholder="e.g. Machine Learning")
        difficulty = gr.Dropdown(["Beginner", "Intermediate", "Advanced"], value="Beginner", label="Difficulty")
        goals = gr.Textbox(label="Learning goals", placeholder="e.g. Understand the fundamentals and build a small project", lines=3)
        build = gr.Button("Generate Learning Plan", variant="primary")
        syllabus = gr.Markdown()
        build.click(build_plan, [topic, difficulty, goals], syllabus)

    with gr.Tab("2. AI Instructor"):
        chatbot = gr.Chatbot(type="messages", height=500)
        message = gr.Textbox(label="Ask your instructor", placeholder="Ask a question or say 'start the lesson'...")
        with gr.Row():
            send = gr.Button("Send", variant="primary")
            clear = gr.Button("Reset Conversation")
        send.click(respond, [message, chatbot], [message, chatbot])
        message.submit(respond, [message, chatbot], [message, chatbot])
        clear.click(lambda: ([], ""), outputs=[chatbot, message])
        clear.click(teaching_agent.reset)


if __name__ == "__main__":
    demo.launch()
