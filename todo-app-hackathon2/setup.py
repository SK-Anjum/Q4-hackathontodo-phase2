from setuptools import setup, find_packages

setup(
    name="todo-app",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        'console_scripts': [
            'todo-app=todo_app.main:main',
        ],
    },
    author="Todo App Developer",
    description="A simple command-line todo application that stores all tasks in memory",
    python_requires='>=3.12',
)