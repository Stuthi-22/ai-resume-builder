\# AI Resume Builder



A web app that helps students build a professional resume. Fill in your details, let AI write your professional summary, preview the resume live, and download it as a PDF.



\## Features



\- Form for contact details, skills, education, projects and experience

\- Live resume preview that updates as you type

\- AI-generated professional summary using the Gemini API

\- One-click PDF download



\## Tech Stack



\- Python

\- Streamlit (web interface)

\- Google Gemini API (AI summary)

\- fpdf2 (PDF generation)

\- python-dotenv (secure API key handling)



\## How to Run Locally



1\. Clone the repository:



```

git clone https://github.com/Sthuthi-22/ai-resume-builder.git

cd ai-resume-builder

```



2\. Create and activate a virtual environment:



```

python -m venv venv

venv\\Scripts\\activate

```



3\. Install the dependencies:



```

python -m pip install streamlit google-genai python-dotenv fpdf2

```



4\. Get a free API key from Google AI Studio (https://aistudio.google.com/apikey) and create a file named `.env` in the project folder with this line:



```

GEMINI\_API\_KEY=your\_api\_key\_here

```



5\. Run the app:



```

python -m streamlit run app.py

```



The app opens in your browser at http://localhost:8501



\## Security



The API key is stored in a `.env` file, which is listed in `.gitignore` so it is never uploaded to GitHub.



\## Future Improvements



\- Job description matching with keyword suggestions

\- AI improvement of project descriptions

\- Multiple PDF templates

\- Clickable links in the PDF



\## Author



Dadisetti Stuthi

B.Tech CSE (AI), Pragati Engineering College

GitHub: https://github.com/Sthuthi-22

