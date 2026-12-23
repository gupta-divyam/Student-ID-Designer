# Student ID Designer

Create a printable student ID card from student details in a browser. A small Python server runs the project locally.

## Features

- Enter a student's name, roll number, class and school.
- Change the card and header colours and see the preview update.
- Export the completed card as an HTML file for printing.

## Run

Requires Python 3 and a modern browser. From the project folder, run:

```bash
python3 main.py
```

Open http://127.0.0.1:8000, enter the details and select **Export HTML**. Open the downloaded file and use your browser's print command.

## Files

- `main.py` — local HTTP server
- `card_generator.py` — loads the page and stylesheet
- `template.html` — form, preview and export logic
- `style.css` — screen and print styling

Student details stay in your browser during use; this project does not provide accounts or database storage.
