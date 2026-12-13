# StackFS: Python File Manager

A file management tool built with Python's **`pathlib`** that lets you **create, read, update and delete** text files. It comes in two versions: a simple terminal (CLI) program and a styled **Streamlit** web app with a dark glass-style interface.

**🔗 Live Demo:** https://file-handling-python-ghfl5s9xymaruvtzhxi9us.streamlit.app/

![Home screen]![Uploading Home.png…]()


---

## Features

- **Create:** make a new text file with content, with a check that stops you from overwriting an existing file
- **Read:** open a file and preview its content along with the character count
- **Update:** rename a file, append content to it, or overwrite it
- **Delete:** remove a file safely, with a clear message if it does not exist
- **File browser:** list the files in the workspace with their size and last modified time
- **Quick pick:** select an existing file from a dropdown instead of typing its name
- **Safe paths:** file paths must stay inside the workspace, so names like `../something` are rejected
- **Error handling:** every operation returns a clear success or error message
- **Two versions:** `main.py` for the terminal and `app.py` for the web UI

## Tech Stack

| Part | Tools |
|---|---|
| Language | Python 3 |
| File handling | `pathlib`, built-in `open()` |
| Web UI | Streamlit, custom CSS, inline SVG |
| Other modules | `datetime`, `html`, `os` |

## Project Structure

```
file-handling-python/
├── main.py            # CLI version (create, read, update, delete)
├── app.py             # Streamlit web app (StackFS)
├── requirements.txt   # Dependencies
├── screenshots/       # README images
├── .gitignore
└── README.md
```

The `workspace/` folder is created automatically the first time the app runs.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/annasansari634-star/file-handling-python.git
cd file-handling-python

# 2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt
```

### Run the web app

```bash
streamlit run app.py
```

It opens at `http://localhost:8501`. Files are saved in the `workspace/` folder next to `app.py`.

### Run the CLI version

```bash
python main.py
```

Choose an option:

```
press 1 for creating a file
press 2 for reading a file
press 3 for updating a file
press 4 for deleting a file
```

> Demo note: on the live demo, files are stored on the server, shared between visitors and reset when the app restarts.

## How It Works

Every operation is a small function built on `pathlib.Path`:

| Operation | What it does |
|---|---|
| Create | Checks `path.exists()`, then writes the file with `open(path, "w")` |
| Read | Checks the file exists, then reads it with `open(path, "r")` |
| Rename | Uses `path.rename(new_path)` after checking the new name is free |
| Append | Opens the file in `"a"` mode and adds a new line |
| Overwrite | Opens the file in `"w"` mode and replaces the content |
| Delete | Removes the file with `path.unlink()` |

In the web app, `resolve_file_path()` turns every file name into a full path and rejects anything that falls outside the workspace or points to a folder. All functions return a `(success, message)` pair, which the UI shows as a banner.

## What I Learned

- Doing file CRUD with `pathlib` instead of only `os`
- Handling errors with `try / except` and showing useful messages
- Validating paths so file operations stay inside one folder
- Using Streamlit `session_state` to keep the app's mode, file name and messages
- Building the same logic as both a CLI program and a web UI

## Future Improvements

- [ ] Loop the CLI menu so it runs until the user quits
- [ ] Support folders (create, list, delete)
- [ ] Add a confirmation step before deleting
- [ ] Download and upload buttons in the web app
- [ ] Search files by name
- [ ] Unit tests with `pytest`

## Author

**Annas Ansari**  
BSc AI student, SIWS College, Mumbai

- GitHub: [@annasansari634-star](https://github.com/annasansari634-star)
- LinkedIn: [linkedin.com/in/ansari-annas-47a623448](https://www.linkedin.com/in/ansari-annas-47a623448/)
