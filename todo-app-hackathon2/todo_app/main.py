#!/usr/bin/env python3
"""
Main entry point for the Todo In-Memory Python Console App
"""

from todo_app.cli.menu import Menu


def main():
    """
    Main function to run the todo application.
    """
    menu = Menu()
    menu.run()


if __name__ == "__main__":
    main()