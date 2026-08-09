"""Stateful AI instructor for EduGPT."""

import os
from typing import List
from openai import OpenAI


class TeachingGPT:
    """Teach a learner through a generated syllabus while preserving context."""

    def __init__(self) -> None:
        self.syllabus = ""
        self.topic = ""
        self.difficulty = "Beginner"
        self.history: List[dict] = []

    @property
    def _client(self) -> OpenAI:
        return OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

    @property
    def _model(self) -> str:
        return os.environ.get("OPENAI_MODEL", "gpt-4o-mini")

    def seed_agent(self, syllabus: str, topic: str, difficulty: str = "Beginner") -> None:
        self.syllabus = syllabus
        self.topic = topic
        self.difficulty = difficulty
        self.history = []

    def reset(self) -> None:
        self.history = []

    def human_step(self, human_input: str) -> None:
        self.history.append({"role": "user", "content": human_input.strip()})

    def instructor_step(self) -> str:
        system = f"""You are EduGPT, a patient and practical AI instructor.
Teach the learner about {self.topic} at a {self.difficulty} level.
Follow the syllabus in order and do not skip ahead unless the learner explicitly asks.
Explain concepts clearly, use examples, ask short checks for understanding, and give practical exercises.
Use the conversation history to avoid repeating explanations. When appropriate, tell the learner what to study next.

SYLLABUS:
{self.syllabus}
"""
        messages = [{"role": "system", "content": system}] + self.history[-12:]
        response = self._client.chat.completions.create(
            model=self._model,
            temperature=0.7,
            messages=messages,
        )
        answer = response.choices[0].message.content.strip()
        self.history.append({"role": "assistant", "content": answer})
        return answer


teaching_agent = TeachingGPT()
