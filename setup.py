from setuptools import setup, find_packages
from pathlib import Path

readme = Path(__file__).with_name("README.md")
long_description = readme.read_text(encoding="utf-8") if readme.exists() else ""

setup(
    name="devtools-suite",
    version="1.1.0",
    description="DevTools Suite - practical CLI tools for developers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "psutil>=5.9.0",
        "colorama>=0.4.6",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "devtools=devtools_suite.__main__:main",
        ],
    },
)
