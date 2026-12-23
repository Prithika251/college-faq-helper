# Design

## Flow
1. Student enters a question.
2. Flask checks the question.
3. FAQ section is searched.
4. If no section is found, show the unknown reply.
5. If a section is found, AI answers using only that section.
6. If AI fails, show the FAQ text.

## Files
| File | One job |
|---|---|
| app.py | Handles web routes |
| service.py | Decides the answer |
| faq.py | Searches FAQ |
| ai.py | Calls AI |
| limiter.py | Limits AI calls |
| data/faq.md | Stores FAQ |
| templates/index.html | Shows web page |
| static/style.css | Styles web page |
| tests/ | Stores tests |

## Routes
| Route | Method | Purpose |
|---|---|---|
| / | GET, POST | Web page |
| /api/ask | POST | Returns answer |
| /health | GET | Checks app status |

## Decisions
- Flask for the web application.
- Word matching for FAQ search.
- No database.
- API key stored in environment variable.
- If AI fails, show FAQ text.

## Build route
Python and Flask.

Approved by: __________ Date: ______

Build route: Continue with the existing Python Flask project.