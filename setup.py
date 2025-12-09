from setuptools import setup, find_packages

setup(
    name="performance-analyzer",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "tabulate>=0.9.0",
    ],
    entry_points={
        "console_scripts": [
            "analyze-performance=performance_analyzer.cli:main",
        ],
    },
    python_requires=">=3.8",
)