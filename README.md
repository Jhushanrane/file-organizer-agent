# File Organizer Agent 🗂️

An AI-powered agent that automatically scans a messy folder, categorizes files using the Gemini API, and organizes them into appropriate subfolders — with a human-in-the-loop confirmation step before making any changes.

## How It Works

This project demonstrates a simple **agentic loop**:

1. **Perceive** — Scans the target folder and lists all files
2. **Reason** — Sends the file list to Gemini, which decides which category each file belongs to (Images, Documents, Videos, Audio, Archives, Code, Others)
3. **Confirm** — Shows a dry-run preview of the proposed changes before touching any files
4. **Act** — Executes real filesystem operations (creates folders, moves files) based on the LLM's decisions
5. **Report** — Summarizes exactly what was moved and where

Unlike a simple chatbot wrapper, this agent takes real action on the file system based on its own reasoning — a core building block of agentic AI systems.

## Tech Stack

- Python
- Google Gemini API (`google-genai`)
- `os` / `shutil` for filesystem operations

## Setup

1. Clone this repo
```bash
git clone https://github.com/Jhushanrane/file-organizer-agent.git
cd file-organizer-agent
```

2. Install dependencies
```bash
pip install google-genai python-dotenv
```

3. Add your Gemini API key
Create a `.env` file in the root directory:
4. Add files to organize
Place any files you want sorted into the `messy_folder/` directory.

5. Run the agent
```bash
python organizer_agent.py
```
## Example Output

```
Scanning folder...
Found 5 files: ['photo.png', 'report.pdf', 'song.mp3', 'movie.mp4', 'script.py']
Asking LLM to categorize...
Decided categories: {'photo.png': 'Images', 'report.pdf': 'Documents', 'song.mp3': 'Audio', 'movie.mp4': 'Videos', 'script.py': 'Code'}

DRY RUN -- no files will be moved yet:
  photo.png -> Images/
  report.pdf -> Documents/
  song.mp3 -> Audio/
  movie.mp4 -> Videos/
  script.py -> Code/

Proceed with actual move? (y/n): y
Organizing files...

Done! Report:
 - Moved 'photo.png' -> Images/
 - Moved 'report.pdf' -> Documents/
 - Moved 'song.mp3' -> Audio/
 - Moved 'movie.mp4' -> Videos/
 - Moved 'script.py' -> Code/
```
## Future Improvements

- Support recursive subfolder organization
- Add undo functionality
- Config file for custom categories
- Batch processing for large directories

## Author

Built by [Jhushan Rane] as part of an AI/software portfolio focused on agentic systems and automation.
