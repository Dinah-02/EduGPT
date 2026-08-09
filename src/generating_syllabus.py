"""Curriculum generation for EduGPT.

The module uses three focused LLM roles to turn a learner's topic and goals
into a structured, practical learning roadmap.
"""

import os
from openai import OpenAI


def _client() -> OpenAI:
    return OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


def _model() -> str:
    return os.environ.get("OPENAI_MODEL", "gpt-4o-mini")


def _ask(system: str, user: str, temperature: float = 0.4) -> str:
    response = _client().chat.completions.create(
        model=_model(),
        temperature=temperature,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    return response.choices[0].message.content.strip()


def generate_syllabus(topic: str, difficulty: str = "Beginner", goals: str = "") -> str:
    """Generate a personalized curriculum from the learner's inputs."""
    topic = topic.strip()
    goals = goals.strip() or "Build a solid practical understanding and apply the concepts."

    specification = _ask(
        "You are a learning-experience designer. Convert a learner request into a precise curriculum brief. "
        "Identify prerequisites, target outcomes, practical skills, and the right progression for the requested level.",
        f"Topic: {topic}\nDifficulty: {difficulty}\nLearning goals: {goals}",
        0.3,
    )

    roadmap = _ask(
        "You are a senior curriculum architect. Design a coherent learning roadmap from a curriculum brief. "
        "Prioritize concepts in dependency order and balance theory with practice.",
        f"Curriculum brief:\n{specification}\n\nCreate a roadmap with 5-8 modules. For every module include: objective, key concepts, a hands-on activity, and a checkpoint.",
        0.4,
    )

    syllabus = _ask(
        "You are the final curriculum editor. Turn the draft roadmap into a clear learner-facing syllabus. "
        "Keep it concise but useful. Include prerequisites, learning outcomes, modules in order, practice, checkpoints, and a capstone. "
        "Do not mention internal agents or prompt design.",
        f"Learner topic: {topic}\nDifficulty: {difficulty}\nGoals: {goals}\n\nDraft roadmap:\n{roadmap}",
        0.2,
    )

    return syllabus
