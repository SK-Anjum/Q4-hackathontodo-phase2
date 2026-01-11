#!/usr/bin/env python3
"""
Simple run script for the Todo In-Memory Python Console App
"""

import sys
import os

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from todo_app.cli.menu import Menu

def main():
    """
    Main function to run the todo application.
    """
    menu = Menu()
    menu.run()

if __name__ == "__main__":
    main()