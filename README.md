# LocalTaste – Local Restaurant Review Site

This is a simple Flask web application implementing the **LocalTaste** concept:
a local restaurant review site where users can register, log in, browse restaurants,
and leave reviews.

## Quick start

1. Create and activate a virtual environment (example using `python -m venv venv`).
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the development server:

   ```bash
   python run.py
   ```

4. Open http://127.0.0.1:5000 in your browser.

On first run, a SQLite database (`localtaste.db`) will be created with two sample
restaurants so you can immediately see content on the homepage.

## Notes for the report

- Uses **Flask**, **Flask-SQLAlchemy**, **Flask-Login**, and **Flask-WTF** instead of
  writing everything from scratch, to focus on application logic and security best
  practices.
- Database schema matches the core entities from Part 1: `User`, `Restaurant`,
  and `Review`.
- Features included:
  - User registration & login
  - Restaurant listing and detail pages
  - Search by name and cuisine
  - Authenticated review submission and rating aggregation
