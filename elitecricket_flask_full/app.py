import os
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
import csv, datetime, json

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET', 'change-this-secret')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')

NAV = [
    ('Home', 'home'),
    ('Programs', 'programs'),
    ('Coaches', 'coaches'),
    ('Schedule', 'schedule'),
    ('Gallery', 'gallery'),
    ('Blog', 'blog_index'),
    ('Testimonials', 'testimonials'),
    ('Contact', 'contact'),
]

@app.context_processor
def inject():
    return {'nav_links': NAV, 'year': datetime.datetime.now().year}

@app.route('/')
def home():
    return render_template('home.html', title='Elite Cricket Academy - McKinney, TX')

@app.route('/programs')
def programs():
    programs = [
        {'title':'Beginners (Age 5-8)', 'desc':'Soft ball, basics, fitness & fun drills.'},
        {'title':'Intermediate (Age 9-13)', 'desc':'Hard ball, in-house matches, tournaments.'},
        {'title':'High Performance (Age 14+)', 'desc':'Advanced training, 1:1 coaching.'},
    ]
    return render_template('programs.html', programs=programs, title='Programs')

@app.route('/coaches')
def coaches():
    coaches = [
        {'name':'Head Coach - John Doe', 'bio':'Former first-class player with 10+ years coaching experience.'},
        {'name':'Assistant Coach - Jane Smith', 'bio':'Level-2 certified coach focused on bowling and fielding.'},
    ]
    return render_template('coaches.html', coaches=coaches, title='Coaches')

@app.route('/schedule')
def schedule():
    sessions = [
        {'day':'Monday-Friday', 'time':'6:00 PM - 8:00 PM', 'level':'All Levels', 'location':'5088 Baxter Well Rd, McKinney, TX'},
    ]
    return render_template('schedule.html', sessions=sessions, title='Schedule')

@app.route('/gallery')
def gallery():
    images = [
        url_for('static', filename='img/flyer.jpg'),
        url_for('static', filename='img/logo.png'),
    ]
    return render_template('gallery.html', images=images, title='Gallery')

@app.route('/contact', methods=['GET','POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')
        # Save to CSV
        csv_path = os.path.join(DATA_DIR, 'contacts.csv')
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(csv_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([datetime.datetime.now().isoformat(), name, email, phone, message])
        flash('Thanks! Your message has been received.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', title='Contact')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        form = request.form.to_dict()
        csv_path = os.path.join(DATA_DIR, 'registrations.csv')
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(csv_path, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([datetime.datetime.now().isoformat(), form.get('name'), form.get('age'), form.get('program'), form.get('parent'), form.get('phone'), form.get('email')])
        flash('Registration submitted! We will contact you shortly.', 'success')
        return redirect(url_for('register'))
    return render_template('register.html', title='Register')

@app.route('/blog')
def blog_index():
    posts = []
    posts_dir = os.path.join(BASE_DIR, 'blog_posts')
    for fn in sorted(os.listdir(posts_dir), reverse=True):
        if fn.endswith('.json'):
            with open(os.path.join(posts_dir, fn), encoding='utf-8') as f:
                posts.append(json.load(f))
    return render_template('blog_index.html', posts=posts, title='Blog')

@app.route('/blog/<slug>')
def blog_post(slug):
    p = os.path.join(BASE_DIR, 'blog_posts', f'{slug}.json')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as f:
            post = json.load(f)
        return render_template('blog_post.html', post=post, title=post.get('title'))
    else:
        return ("Not found", 404)

@app.route('/testimonials')
def testimonials():
    tfile = os.path.join(DATA_DIR, 'testimonials.json')
    testimonials = []
    if os.path.exists(tfile):
        with open(tfile, encoding='utf-8') as f:
            testimonials = json.load(f)
    return render_template('testimonials.html', testimonials=testimonials, title='Testimonials')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
