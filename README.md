# Autohacker 3

A little patcher for Cave Story. Python 3 rewrite of CarrotLord's original Autohacker (pre-GitHub era).

## What is this?

Autohacker 3 is a small GUI tool that applies hexadecimal and `.xml` patches to an executable file. It was originally designed for **Cave Story** and its mods, but you can patch anything you want — just don't blame me if it doesn't work! Think before acting!

### History

This project has a long story.

Everything started when I was looking for a tool that could run on a very bad computer (like the ones Cave Story was meant to run on), and I found **Autohacker 2**, a tool created by **CarrotLord** back in the days before GitHub even existed. But there was a problem: it was written in Python 2!

My computer has Python 3.8.10, so I decided to port it. **Autohacker 2: Rebirth** was born (private version). I added `.xml` support and fixed some bugs, but it was still a CLI tool. So I decided to restart the project as **Autohacker 3**.

This version brings a very light GUI and can run on low-end computers. It was tested on a netbook with 1 GB of RAM and an Intel Atom N450. Some parts of the code are intentionally left untouched as a tribute to its original creator, CarrotLord. Sometimes, scars are part of the history.

### Requirements

- **Python 3.8** or higher. This is because Python 3.8 is the last version officially supported by Windows 7. (Note: the code was written on Python 3.8.10.)
- **Tkinter**: it usually comes with Python, so you probably already have it.
- No external libraries needed. And a computer, obviously!

### How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run: python autohacker.py

## Notes

- There's no ".exe" provided for now. So if you don't have Python installed you can get it from https://www.python.org/
- The hex files of example were taked from https://github.com/CaveStoryModdingCommunity/FreewareHacks
- The Program has its own instructions inside.
- I'm new to this area, and this is my first project published on GitHub!!

## Credits

- **Original concept**: CarrotLord (We miss you)
- **Python 3 rewrite and modernization**: By LAIB (me)
- **Example hex files**: Cave Story Modding Comunity (Freeware Hacks)
- **License**: MIT. See the LICENSE file for details
