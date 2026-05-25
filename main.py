#!/usr/bin/env python3
"""NScripter Pygame - Main entry point"""
import sys
import os

# Add the py directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nswindow import NsWindow
from entry.nsdata import NsData


def main():
    # Determine the game data path
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = "./"

    # Ensure path ends with separator
    if not path.endswith(os.sep) and not path.endswith("/"):
        path += os.sep

    print(f"NScripter Pygame - Starting with path: {path}")

    # Create window
    window = NsWindow()

    # Create game data
    nd = NsData()

    # Initialize the window with game data
    window.init(nd, path)

    # Main event loop (runs in parallel with NScripter thread)
    import pygame
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if window.nd is not None:
                    mx = event.pos[0] * NsWindow.INTERNAL_W // NsWindow.SCREEN_W
                    my = event.pos[1] * NsWindow.INTERNAL_H // NsWindow.SCREEN_H
                    window.nd.click = True
                    window.nd.click_x = mx * 2
                    window.nd.click_y = my * 2
                    if window.ns is not None:
                        window.ns.click(mx * 2, my * 2)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # Process render requests from sub-thread
        window.process_render_request()

        clock.tick(30)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
