# Elite Cricket Academy - Flask Project

## What this contains
- Flask app with pages: Home, Programs, Coaches, Schedule, Gallery, Blog, Testimonials, Contact, Register
- Saves contact and registrations to CSV files in `data/`
- Blog posts are simple JSON files in `blog_posts/`
- passenger_wsgi.py included for cPanel/Passenger deployments (GoDaddy Linux hosting recommended)

## Quick start (local)
```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export FLASK_APP=app.py
export FLASK_ENV=development
flask run --host=0.0.0.0 --port=5000
```

## Deployment on GoDaddy (Linux/cPanel with Passenger)
1. Use a Linux hosting plan (cPanel) or VPS. Passenger works on cPanel Python App.
2. Upload project to your app root via File Manager or FTP.
3. Ensure `passenger_wsgi.py` is in the root and `requirements.txt` installed in the virtualenv.
4. Set environment variables in cPanel for `FLASK_SECRET` etc. (optional)
5. Restart the application from cPanel.

## Notes
- Contact and registration are stored locally as CSV. You can integrate SMTP or a DB later.
- Add blog posts as JSON files into `blog_posts/` (example provided).
