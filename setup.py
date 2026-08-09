from pathlib import Path
from setuptools import find_namespace_packages, setup

BASE_DIR = Path(__file__).parent
requirements = [
    line.strip()
    for line in (BASE_DIR / "requirements.txt").read_text().splitlines()
    if line.strip() and not line.startswith("#")
]

setup(
    name="edugpt-personalized-learning",
    version="1.0.0",
    description="AI-powered personalized learning assistant with curriculum generation and an interactive instructor.",
    python_requires=">=3.10",
    packages=find_namespace_packages(),
    install_requires=requirements,
)
