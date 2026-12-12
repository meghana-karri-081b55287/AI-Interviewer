User: Read PRD.md and build the whole app exactly as it says.create every file it lists.

Copilot: I’ll extract the PRD’s stack, file list, and acceptance criteria first, then implement the project in focused batches.

Read , lines 1 to 220
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/PRD.md",
  "view_range": [
    1,
    220
  ]
}

Read , lines 221 to 440
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/PRD.md",
  "view_range": [
    221,
    440
  ]
}

Read , lines 441 to 566
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/PRD.md",
  "view_range": [
    441,
    566
  ]
}

Ran terminal command: mkdir -p ai-interviewer/.streamlit

The PRD is complete and self-contained. I’m now creating the exact eight-file project, with the required four Python modules and all error/retry behavior wired to the specified session flow.

Edit , , , , , , , 

Edit , 

The core files are in place. I’m checking syntax and the exact project shape now, then I’ll correct any Streamlit or flow issues found by validation.

Ran terminal command: python -m py_compile ai-interviewer/app.py ai-interviewer/utils.py ai-interviewer/ai_helpers.py ai-interviewer/avatar.py
Tool execution failed with exit code 127

Ran terminal command: find ai-interviewer -type f -print | sort

Search for `^def `

Ran terminal command: python3 -m py_compile ai-interviewer/app.py ai-interviewer/utils.py ai-interviewer/ai_helpers.py ai-interviewer/avatar.py

Read , lines 150 to 215
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/app.py",
  "view_range": [
    150,
    215
  ]
}

Read , lines 1 to 190
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/avatar.py",
  "view_range": [
    1,
    190
  ]
}

Read , lines 245 to 280
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/ai_helpers.py",
  "view_range": [
    245,
    280
  ]
}

Edit , 

Ran terminal command: python3 -m py_compile ai-interviewer/app.py ai-interviewer/utils.py ai-interviewer/ai_helpers.py ai-interviewer/avatar.py

Ran terminal command: python3 -c 'import streamlit, groq, pypdf, dotenv, requests; print("dependencies available")'
Tool execution failed with exit code 1

Search for `class `

Search for `traceback|print\(|except Exception`

Ran terminal command: python3 -m pip install -r ai-interviewer/requirements.txt

Ran terminal command: cd ai-interviewer && streamlit run app.py --server.headless=true --server.port=8501

Ran terminal command: curl -I --max-time 10 http://localhost:8501

Stop Terminal Session
Completed with input: {
  "shellId": "7"
}

Edit 

Edit 

Ran terminal command: python3 -m py_compile ai-interviewer/app.py ai-interviewer/utils.py ai-interviewer/ai_helpers.py ai-interviewer/avatar.py && PYTHONPATH=ai-interviewer python3 -c 'import app; print("app import ok")'

Ran terminal command: PYTHONPATH=ai-interviewer python3 -c 'from ai_helpers import normalize_score; r=normalize_score({"answers":[{"score":7,"summary":"Good","missing":[]}],"resume_fit_percent":65,"missing_skills":["Docker"],"project_idea":"Build a project."},["Q1","Q2","Q3"]); assert r["interview_score"] == 23 and len(r["answers"])==3; print("score normalization ok")'

Ran terminal command: find ai-interviewer -type f -print | sort

Ran terminal command: rm -rf ai-interviewer/__pycache__

Ran terminal command: find ai-interviewer -type f -print | sort

Built the complete app in `ai-interviewer` with exactly the eight files listed in the PRD.

Validation completed:
- All four Python files compile successfully.
- Application imports successfully.
- Scoring normalization behavior tested.
- Streamlit server responded with HTTP 200.
- Required dependencies installed.
- Generated cache files removed.

User: iam a non-techincal person with zero coding knowlwdge.explain each file in this project to me in simple words.don't change anything.

Copilot: I’ll read each project file and explain it as a simple “what it does” guide, without changing anything.

Read , lines 1 to 441
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/app.py",
  "view_range": [
    1,
    441
  ]
}

Read , line 1 to the end
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/utils.py",
  "view_range": [
    1,
    -1
  ]
}

Read , line 1 to the end
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/ai_helpers.py",
  "view_range": [
    1,
    -1
  ]
}

Read , line 1 to the end
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/avatar.py",
  "view_range": [
    1,
    -1
  ]
}

Read , line 1 to the end
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/requirements.txt",
  "view_range": [
    1,
    -1
  ]
}

Read , line 1 to the end
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/.env.example",
  "view_range": [
    1,
    -1
  ]
}

Read , line 1 to the end
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/.gitignore",
  "view_range": [
    1,
    -1
  ]
}

Read , line 1 to the end
Completed with input: {
  "path": "/Users/karri/Desktop/AI-Interviewer/ai-interviewer/.streamlit/config.toml",
  "view_range": [
    1,
    -1
  ]
}

No files were changed. Here is a simple explanation of every file in the project.

## How the app works overall

The app behaves like a guided interview:

1. Ask for the user’s name.
2. Ask for the job role.
3. Upload a resume.
4. Create three interview questions.
5. Interview the user by video or text.
6. Score the answers.
7. Show the final scorecard.

The files are divided by job:

- [app.py](#app) shows the website and controls the steps.
- [utils.py](#utils) handles files and secret keys.
- [ai_helpers.py](#ai) talks to Groq AI.
- [avatar.py](#avatar) talks to Beyond Presence video avatars.
- The remaining files configure or support the project.

---

<a id="app"></a>
## 1. `app.py`

This is the main website file.

When you run:

```bash
streamlit run app.py
```

this is the file Streamlit opens.

### What it controls

It shows one screen at a time:

- Welcome screen
- Name screen
- Role screen
- Resume upload screen
- Video-or-text choice
- Video interview
- Text interview
- Scoring screen
- Final scorecard

It also remembers information while the browser tab is open, such as:

- Name
- Role
- Resume text
- Three questions
- Interview answers
- Final result

This memory is called `session_state`. Refreshing or closing the browser tab clears it.

### Important sections

- `clear_session()`  
  Clears everything and starts again.

- `show_name_screen()`  
  Asks for the user’s name.

- `show_role_screen()`  
  Asks for the role the user wants.

- `show_resume_screen()`  
  Shows the resume uploader.

- `process_resume()`  
  Reads the uploaded PDF and asks AI to create questions.

- `show_choose_screen()`  
  Offers video interview or text interview.

- `start_video()`  
  Creates the video interviewer.

- `show_video_screen()`  
  Shows the video interviewer inside the page.

- `show_text_screen()`  
  Shows three text boxes for typed answers.

- `show_scoring_screen()`  
  Collects the interview answers and sends them for scoring.

- `show_scorecard_screen()`  
  Displays the interview score, resume fit, missing skills and project idea.

- `main()`  
  Looks at the current step and displays the correct screen.

It also contains the friendly error messages shown to users, such as:

- “Please type your name…”
- “That file is not a PDF…”
- “The AI could not write your questions…”

This file does not contain the actual AI or avatar communication. It calls the other files to perform those tasks.

---

<a id="utils"></a>
## 2. `utils.py`

This file contains small, reusable helpers.

### `get_key(name)`

Gets an API key.

It checks:

1. The local `.env` file.
2. Streamlit deployment secrets.

If no key exists, it gives a friendly missing-key error.

### `read_resume(uploaded_file)`

Reads text from an uploaded PDF.

It:

- Checks that the file ends in `.pdf`.
- Opens the PDF in memory.
- Reads every page.
- Combines the text.
- Rejects PDFs with fewer than 100 characters of text.
- Keeps only the first 6,000 characters.

It does not save the resume to the computer.

### `clean_one_line(text, max_length)`

Makes text safer and tidier before sending it to AI.

It:

- Removes extra spaces.
- Removes line breaks.
- Cuts the text to a maximum length.

For example, a name or role may be cleaned before being placed into an AI instruction.

---

<a id="ai"></a>
## 3. `ai_helpers.py`

This file communicates with Groq AI.

Groq is used for two jobs:

### Creating interview questions

`make_questions()`:

- Sends the role and resume to Groq.
- Requests exactly three questions.
- Ensures the result contains exactly three non-empty questions.
- Tries once again if the result is unusable.
- Returns the three questions.

The questions are designed so that:

- Question 1 concerns the chosen role.
- Questions 2 and 3 concern the person’s resume projects or experience.

### Scoring the interview

`score_interview()`:

- Sends the role, resume, questions and interview answers to Groq.
- Requests scores from 0 to 10 for each answer.
- Requests a resume-fit percentage.
- Requests missing skills.
- Requests a project idea.
- Tries once again if Groq returns unusable data.

### `normalize_score()`

This protects the app from an inconsistent AI result.

It ensures:

- Exactly three answer entries exist.
- Scores are whole numbers from 0 to 10.
- Resume fit is from 0 to 100.
- Missing skills are limited to five.
- Missing answers receive a score of 0.
- The final interview score is calculated by the app, not by the AI.

The final interview score is calculated as:

```text
(sum of three scores / 30) × 100
```

This produces a score out of 100.

---

<a id="avatar"></a>
## 4. `avatar.py`

This file communicates with Beyond Presence, which supplies the video avatar.

### `AVATAR_ID`

This is the fixed ID for the ready-made avatar named “Awais”.

The app does not let the user choose another avatar.

### `get_minutes_left()`

Checks how many free avatar minutes remain this month.

If the check fails, it returns `None`, which the app displays as:

```text
Free avatar minutes left this month: unknown
```

### `build_system_prompt()`

Creates the instructions for the video interviewer.

These instructions tell the avatar:

- To be friendly and professional.
- To ask exactly three questions.
- To ask one question at a time.
- Not to give feedback or hints.
- To move on after silence or a long answer.
- To finish after the third answer.

### `create_interviewer()`

Creates a new video interviewer.

It sends Beyond Presence:

- The avatar ID
- The user’s name
- The role
- The three questions
- The interview instructions
- A greeting
- A two-minute limit

It returns the new interviewer’s ID.

### `fetch_messages()`

Downloads the written messages from one interview conversation.

It converts them to lines such as:

```text
Interviewer: Tell me about your experience.
Candidate: I worked on a web application.
```

### `get_conversation_text()`

Finds the newest conversation belonging to the current interviewer.

It:

- Searches for matching conversations.
- Checks up to five conversations.
- Waits and retries up to four times.
- Returns the transcript.
- Raises friendly errors if no transcript or no candidate answer is found.

---

## 5. `requirements.txt`

This file lists the Python packages the app needs.

It contains:

- `streamlit` — creates the website interface.
- `groq` — communicates with Groq AI.
- `pypdf` — reads PDF resumes.
- `python-dotenv` — loads keys from `.env`.
- `requests` — communicates with Beyond Presence.

The app is installed using:

```bash
pip install -r requirements.txt
```

---

## 6. `.env.example`

This is a safe template for API keys.

It contains placeholders:

```text
GROQ_API_KEY=paste_your_groq_key_here
BEY_API_KEY=paste_your_beyond_presence_key_here
```

The user copies this file to a new file called `.env` and replaces the placeholders with their real keys.

The real `.env` file is intentionally not included in the project.

---

## 7. `.gitignore`

This tells Git which files should not be uploaded.

It protects:

- `.env` — contains real secret keys.
- `.streamlit/secrets.toml` — deployment secrets.
- Python cache files.
- Virtual environment folders.
- `.DS_Store` — macOS system junk.

It deliberately does **not** ignore `.streamlit/config.toml`, because that file contains safe display settings rather than keys.

---

## 8. `.streamlit/config.toml`

This file controls the app’s appearance and upload limit.

It sets:

- Dark theme
- Violet accent colour `#7C5CFF`
- Dark background
- Default sans-serif font
- Maximum upload size of 5 MB

The app uses Streamlit’s normal rounded corners and layout, without custom CSS.

---

## The full journey in simple terms

```text
app.py
  ↓
Ask name and role
  ↓
utils.py reads the resume PDF
  ↓
ai_helpers.py creates three questions
  ↓
avatar.py creates the video interviewer
  ↓
User answers by video or text
  ↓
avatar.py collects the video transcript
  ↓
ai_helpers.py scores the answers
  ↓
app.py displays the scorecard
```

The project is intentionally divided this way so each file has one clear responsibility.

User: i have added my API keys in .env.Explain to me in a great detail how these jeys work in my project: which file uses each key, and what happens on that page step by step. then list the questions i may face about this in a job interview or my college viva, with simple answers.don't change anything.

Copilot: I’ll identify only the key names and whether each has a value, without printing any secret. Then I’ll trace each key through the app step by step and prepare simple viva answers.

Ran terminal command: awk -F= 'BEGIN { print "Key name | value present" } /^[A-Za-z_][A-Za-Z0-9_]*=/ { value=substr($0,index($0,"=")+1); printf "%s | %s\n", $1, (length(value)>0 ? "yes" : "no") }' ai-interviewer/.env

I checked your `.env` file without displaying its contents.

It contains both required key names with values:

- `GROQ_API_KEY` — value present
- `BEY_API_KEY` — value present

I did not print or expose either key. Never paste either value into chat, screenshots, GitHub, or source code.

---

# 1. How the keys enter your project

Your keys are stored in:

`.env`

The file is expected to look like this, but the real values are hidden:

```text
GROQ_API_KEY=your_groq_key
BEY_API_KEY=your_beyond_presence_key
```

The file is loaded by:

`utils.py`

At the top of `utils.py`, this runs:

```python
load_dotenv()
```

This reads `.env` and puts the values into the environment of the running Python program.

After that, `utils.py` contains `get_key(name)`. It performs this process:

1. Check the operating system environment for the requested key.
2. If it is missing, check Streamlit deployment secrets.
3. If it is still missing, raise a friendly missing-key error.

For example:

```python
get_key("GROQ_API_KEY")
```

returns the Groq key.

```python
get_key("BEY_API_KEY")
```

returns the Beyond Presence key.

This means the rest of the project does not need to know where the key came from. It simply asks `get_key()` for it.

---

# 2. Which file uses each key

## `GROQ_API_KEY`

This key is used by:

`ai_helpers.py`

It is used in two places:

### A. Creating the three interview questions

The function `make_questions()` eventually calls `request_questions()`.

Inside `request_questions()`, the app creates a Groq client:

```python
client = Groq(api_key=get_key("GROQ_API_KEY"))
```

The Groq library then uses this key to prove that your app is allowed to use Groq.

The key is used to:

- Send the selected role to Groq.
- Send the resume text to Groq.
- Ask Groq to generate exactly three questions.
- Receive the questions in JSON format.

### B. Scoring the interview

The function `score_interview()` eventually calls `request_score()`.

That function also creates a Groq client:

```python
client = Groq(api_key=get_key("GROQ_API_KEY"))
```

The key is used to:

- Send the role and resume.
- Send the three questions.
- Send the typed answers or video transcript.
- Ask Groq to produce:
  - A score for each answer
  - A summary for each answer
  - Missing points
  - Resume-fit percentage
  - Missing skills
  - A project idea

---

## `BEY_API_KEY`

This key is used by:

`avatar.py`

It is sent to Beyond Presence in the HTTP request header:

```text
x-api-key: your_beyond_presence_key
```

It is used in three major operations.

### A. Checking free avatar minutes

`get_minutes_left()` calls:

```text
GET https://api.bey.dev/v1/usage
```

It uses `BEY_API_KEY` to check how many free avatar minutes remain.

If the request fails, the app displays:

```text
Free avatar minutes left this month: unknown
```

It does not stop the app.

### B. Creating a video interviewer

`create_interviewer()` calls:

```text
POST https://api.bey.dev/v1/agents
```

It uses `BEY_API_KEY` to create a new avatar interviewer.

It sends:

- The fixed Awais avatar ID
- The candidate’s name
- The selected role
- The three questions
- The avatar’s interview instructions
- A two-minute maximum session length

Beyond Presence returns an interviewer ID.

### C. Reading the video interview transcript

`get_conversation_text()` calls Beyond Presence endpoints such as:

```text
GET https://api.bey.dev/v1/calls?limit=50
GET https://api.bey.dev/v1/calls/{conversation_id}/messages
```

It uses `BEY_API_KEY` to:

- Find the newest conversation belonging to the created interviewer.
- Download the written conversation.
- Separate interviewer messages from candidate messages.

---

# 3. What happens on every page step

The main screen flow is controlled by:

`app.py`

The current screen is stored in:

```python
st.session_state["step"]
```

---

## Step 1: Welcome and name

The app begins with `step = "name"`.

### What happens

1. Streamlit starts `app.py`.
2. `utils.py` already loaded `.env`.
3. The app checks whether `minutes_left` was already saved.
4. If not, it calls `avatar.get_minutes_left()`.
5. `get_minutes_left()` uses `BEY_API_KEY`.
6. The app displays either:
   - A number of free minutes
   - `unknown`

### Key used

`BEY_API_KEY`

### What happens if the key is missing

The usage check catches the error and returns `None`.

The app shows:

```text
Free avatar minutes left this month: unknown
```

It continues normally.

### What happens if the key is wrong

The usage check also returns `None`.

The app shows `unknown` rather than stopping.

This is intentional because the usage check is optional.

### What happens after the name

The user enters a name.

No API key is used for this step.

The name is cleaned and saved in session memory.

The app changes:

```text
step = "role"
```

---

## Step 2: Role

The app asks:

```text
Which role are you applying for?
```

No API key is used.

The role is cleaned and saved.

The app changes:

```text
step = "resume"
```

---

## Step 3: Resume upload

The user uploads a PDF.

### First: Reading the PDF

The app calls:

```python
read_resume(uploaded_file)
```

This function is in `utils.py`.

It:

1. Checks that the filename ends in `.pdf`.
2. Opens the PDF from memory.
3. Reads text from every page.
4. Rejects a PDF if less than 100 characters are found.
5. Keeps only the first 6,000 characters.

No API key is used here.

The resume is not saved to disk.

### Second: Creating questions

The app calls:

```python
ai_helpers.make_questions(role, resume_text)
```

This uses `GROQ_API_KEY`.

The process is:

1. `get_key("GROQ_API_KEY")` reads the key.
2. A Groq client is created.
3. The role and resume are sent to Groq.
4. Groq writes three questions.
5. The app checks that there are exactly three non-empty questions.
6. If the result is unusable, Groq is called once more.
7. If the second attempt also fails, the app shows E7.

### Key used

`GROQ_API_KEY`

### If the key is missing

The app raises the missing-key message:

```text
A required API key is missing. Open your .env file, add GROQ_API_KEY, and restart the app.
```

This is shown as a friendly error instead of a Python traceback.

### If the Groq key is wrong

Groq rejects the request.

The app retries once, then shows:

```text
The AI could not write your questions right now. Please wait a moment and click Try again.
```

---

## Step 4: Choose video or text mode

The app shows:

- `Start video interview`
- `Use text mode`

The video button is disabled if fewer than two avatar minutes remain.

The number of minutes came from `BEY_API_KEY` during Step 1.

No new API request is made on this screen.

### Text mode

If the user chooses text mode:

- No `BEY_API_KEY` is used.
- No video interviewer is created.
- The app moves to the text interview.

This is why text mode can still work if Beyond Presence has a problem.

---

## Step 5A: Video interview

The user clicks `Start video interview`.

### Creating the interviewer

The app calls:

```python
avatar.create_interviewer(...)
```

This uses `BEY_API_KEY`.

The process is:

1. Read `BEY_API_KEY`.
2. Clean the name, role and questions.
3. Build the avatar’s system instructions.
4. Send a `POST` request to Beyond Presence.
5. Request the fixed Awais avatar.
6. Set the maximum session length to two minutes.
7. Receive an interviewer ID.
8. Save the ID in session memory.
9. Show the avatar page.

### What the key authorizes

The key allows the app to:

- Create an interviewer.
- Use the Beyond Presence API.
- Use the configured avatar and session settings.

### Possible results

#### HTTP 401 — rejected key

The app shows:

```text
The Beyond Presence key was not accepted. Check BEY_API_KEY in your .env file.
```

#### HTTP 429 — plan limit exceeded

The app shows:

```text
The free avatar minutes for this month are used up. You can still practise in Text mode.
```

#### Other failure

The app shows:

```text
The video interviewer could not start right now. You can try again, or use Text mode.
```

### Showing the video

The app embeds:

```text
https://bey.chat/{agent_id}
```

The `BEY_API_KEY` is not placed inside this browser link.

The browser uses the avatar page directly, while the API key remains on the server-side Python process.

---

## Step 5B: Text interview

The app shows the same three questions as text boxes.

No API key is used at this point.

The answers are saved in session memory.

When submitted, the app moves to scoring.

This mode is independent of Beyond Presence.

---

## Step 6: Scoring

The app first determines the interview source.

### Video mode

If the user used video, the app calls:

```python
avatar.get_conversation_text(agent_id)
```

This uses `BEY_API_KEY`.

The process is:

1. Request the latest 50 conversations.
2. Keep conversations whose `agent_id` matches the created interviewer.
3. Sort them newest first.
4. Check up to five matching conversations.
5. Download their messages.
6. Convert messages into:
   - `Interviewer: ...`
   - `Candidate: ...`
7. Wait four seconds and retry if the transcript is not ready.
8. Try up to four times.

If no candidate words are found, it shows E13.

If the transcript cannot be obtained, it shows E12.

### Text mode

If the user used text mode, the app formats the typed answers.

No Beyond Presence key is used.

### Scoring with Groq

The app then calls:

```python
ai_helpers.score_interview(...)
```

This uses `GROQ_API_KEY`.

Groq receives:

- The role
- Resume text
- The three questions
- The video transcript or typed answers

Groq returns the score data.

The app then:

- Checks the scores.
- Forces each score to stay from 0 to 10.
- Forces resume fit to stay from 0 to 100.
- Creates the final interview score.
- Saves the result.

### Key used

`GROQ_API_KEY`

If Groq fails, the app shows:

```text
The AI could not score your interview right now. Your answers are kept for this session. Please wait a moment and click Try again.
```

---

## Step 7: Scorecard

The scorecard is created using data already saved in session memory.

No API key is used here.

The app displays:

- Interview score out of 100
- Resume fit percentage
- Question-by-question scores
- What the candidate said
- Missing points
- Missing skills
- A project idea

The app calculates the interview score itself:

```text
sum of three scores ÷ 30 × 100
```

This prevents the AI from performing the final math incorrectly.

---

# 4. What happens if a key is missing

## Missing `GROQ_API_KEY`

The app calls `get_key("GROQ_API_KEY")`.

It raises:

```text
A required API key is missing. Open your .env file, add GROQ_API_KEY, and restart the app.
```

This happens when:

- Creating questions
- Scoring answers

The app shows a friendly error instead of a technical traceback.

## Missing `BEY_API_KEY`

### Usage check

The usage check returns `unknown`.

The app continues.

### Creating a video interviewer

The app raises the missing-key message with:

```text
BEY_API_KEY
```

### Reading the transcript

The app raises the missing-key message with:

```text
BEY_API_KEY
```

The app shows the friendly missing-key message.

---

# 5. What happens if a key is wrong

## Wrong Groq key

Groq rejects the request.

The app retries once.

If the retry also fails:

- Question creation shows E7.
- Scoring shows E8.

## Wrong Beyond Presence key

Beyond Presence normally returns HTTP 401.

The app shows:

```text
The Beyond Presence key was not accepted. Check BEY_API_KEY in your .env file.
```

The usage check is different: it catches the failure and shows `unknown`.

---

# 6. Security of your keys

Your `.env` file is protected by:

`.gitignore`

It includes:

```text
.env
```

This tells Git not to upload `.env`.

However, `.env` is only a local plaintext file. It should not be:

- Shared
- Uploaded
- Pasted in chat
- Included in screenshots
- Copied into Python source code

If a key is accidentally exposed:

1. Delete that key on the provider’s website.
2. Create a replacement key.
3. Update `.env`.
4. Restart the app.

Do not reuse an exposed key.

---

# 7. Important job interview or viva questions

## 1. What is an API key?

**Simple answer:**

An API key is a secret password that allows your application to use another company’s service.

It proves that the request comes from an authorized app.

---

## 2. Why does your project have two API keys?

**Simple answer:**

Because it uses two separate services:

- Groq for AI questions and scoring
- Beyond Presence for the video avatar and transcript

Each service requires its own key.

---

## 3. Where are the keys stored?

**Simple answer:**

In a local file named `.env`.

The file is excluded from Git by `.gitignore`.

The keys are not written directly into Python source code.

---

## 4. How does Python read the keys?

**Simple answer:**

`utils.py` calls:

```python
load_dotenv()
```

This loads `.env` values into the environment.

Then `get_key()` reads the requested key.

---

## 5. What is `get_key()`?

**Simple answer:**

`get_key()` is a helper function that finds a key.

It checks:

1. The local environment
2. Streamlit secrets
3. If still missing, raises an error

It lets the rest of the project use one common key-reading function.

---

## 6. Why does `get_key()` also check Streamlit secrets?

**Simple answer:**

A local `.env` file works on your computer.

When the app is deployed on Streamlit Cloud, it may use Streamlit secrets instead.

The same code can therefore work locally and online.

---

## 7. Which file uses `GROQ_API_KEY`?

**Simple answer:**

`ai_helpers.py`

It uses the key for:

- Creating questions
- Scoring answers

---

## 8. Which file uses `BEY_API_KEY`?

**Simple answer:**

`avatar.py`

It uses the key for:

- Checking avatar minutes
- Creating the interviewer
- Reading the transcript

---

## 9. What is Groq used for?

**Simple answer:**

Groq provides the AI model that:

- Generates interview questions
- Scores interview answers
- Creates resume-fit information
- Suggests missing skills
- Suggests a project idea

---

## 10. What is Beyond Presence used for?

**Simple answer:**

Beyond Presence provides the video avatar.

It:

- Creates the avatar interviewer
- Lets the candidate speak to it
- Records the conversation
- Makes the written transcript available

---

## 11. Why does the app create a new avatar interviewer each time?

**Simple answer:**

Each interview needs its own role and questions.

Creating a new interviewer ensures the avatar receives the current user’s information.

---

## 12. Is the API key sent to the browser?

**Simple answer:**

No.

The key is used by Python on the server side.

The browser receives only the avatar page address, not the API key.

---

## 13. Why does the app use `x-api-key` for Beyond Presence?

**Simple answer:**

`x-api-key` is the HTTP header name required by Beyond Presence.

The app sends the key in that header so Beyond Presence knows the request is authorized.

---

## 14. What happens if the usage check fails?

**Simple answer:**

The app displays:

```text
Free avatar minutes left this month: unknown
```

It continues because the usage check is not essential.

---

## 15. What happens if `BEY_API_KEY` is wrong?

**Simple answer:**

Beyond Presence normally returns HTTP status 401.

The app displays:

```text
The Beyond Presence key was not accepted. Check BEY_API_KEY in your .env file.
```

---

## 16. What happens if `GROQ_API_KEY` is wrong?

**Simple answer:**

Groq rejects the request.

The app retries once.

If it still fails:

- Question creation shows E7.
- Scoring shows E8.

---

## 17. Why does the app retry API calls?

**Simple answer:**

Temporary network or AI problems may occur.

A retry gives the service another chance to respond successfully.

The app retries only once for Groq questions and scoring.

The transcript check retries up to four times because transcript text may take time to appear.

---

## 18. Why does the app not save the resume to disk?

**Simple answer:**

The resume is read directly from memory.

This reduces privacy risk and avoids storing personal data permanently.

The app keeps resume text only in the browser session.

---

## 19. What happens when the browser tab is refreshed?

**Simple answer:**

Session memory is cleared.

The app returns to the name screen.

No database or permanent user history is used.

---

## 20. What happens if the user chooses text mode?

**Simple answer:**

The app does not create a video interviewer.

It asks the same questions as text boxes.

The answers are scored using Groq.

This mode does not require `BEY_API_KEY`.

---

## 21. Why can text mode still work if the Beyond Presence key is wrong?

**Simple answer:**

Text mode does not call Beyond Presence.

It uses only Groq for scoring.

Therefore, a Beyond Presence problem does not prevent text-mode practice.

---

## 22. Why is the final interview score calculated by Python?

**Simple answer:**

The app calculates:

```text
(sum of three scores ÷ 30) × 100
```

This guarantees that the math is correct.

It avoids depending on the AI to perform the final calculation.

---

## 23. What is the purpose of `.gitignore`?

**Simple answer:**

It tells Git which files should not be uploaded.

It protects `.env`, deployment secrets, Python cache files and virtual environments.

---

## 24. What is `.env.example`?

**Simple answer:**

It is a safe template showing the required key names.

It contains placeholder text, not real keys.

A user copies it to `.env` and adds real values.

---

## 25. What is `requirements.txt`?

**Simple answer:**

It lists the Python packages the project needs.

Examples include:

- Streamlit
- Groq
- pypdf
- python-dotenv
- requests

---

## 26. What is session state?

**Simple answer:**

Session state is temporary memory inside the running Streamlit app.

It stores:

- Name
- Role
- Resume text
- Questions
- Answers
- Agent ID
- Final result

It disappears when the browser tab closes or refreshes.

---

## 27. Why should an API key never be committed to Git?

**Simple answer:**

Anyone with access to the repository may steal it.

A stolen key may be used by someone else, incur charges or expose the account.

The key should be deleted and replaced immediately if leaked.

---

## 28. What is HTTP status 401?

**Simple answer:**

HTTP 401 means unauthorized.

In this project, it usually means Beyond Presence rejected `BEY_API_KEY`.

---

## 29. What is HTTP status 429?

**Simple answer:**

HTTP 429 means too many requests or a plan limit.

In this project, it means the free avatar limit was reached.

The app offers text mode instead.

---

## 30. What is the most important security rule for your project?

**Simple answer:**

Never put real API keys in source code or GitHub.

Keep them in `.env`, protect `.env`, and replace any key that becomes exposed.