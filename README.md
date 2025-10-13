# Personal Portfolio Website - Flask Version

A modern, responsive personal portfolio website built with Flask, showcasing Seyra Galadima's professional background, projects, and contact information.

## Features

- **Responsive Design**: Mobile-first approach with modern CSS Grid and Flexbox
- **Dynamic Navigation**: Active page highlighting and mobile hamburger menu
- **Contact Form**: Server-side validation with client-side enhancement
- **Professional Styling**: Clean, modern design with smooth animations
- **Template System**: Jinja2 templating for maintainable code structure

## Project Structure

```
AiDD_Asg5/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # Jinja2 templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page
│   ├── about.html        # About page
│   ├── resume.html       # Resume page
│   ├── projects.html     # Projects showcase
│   ├── contact.html      # Contact form
│   └── thankyou.html     # Thank you page
└── static/               # Static assets
    ├── styles.css        # Main stylesheet
    └── images/           # Image assets
        └── ProfilePic.JPG
```

## Installation & Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd AiDD_Asg5
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   Navigate to `http://127.0.0.1:5000` or `http://localhost:5000`

## Usage

### Development Mode

The application runs in debug mode by default, which means:
- Automatic reloading when code changes
- Detailed error messages
- Debug toolbar (if installed)

### Production Deployment

For production deployment:

1. **Set a secure secret key**
   ```python
   app.secret_key = 'your-secure-secret-key-here'
   ```

2. **Disable debug mode**
   ```python
   app.run(debug=False)
   ```

3. **Use a production WSGI server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

## Features Overview

### Pages

- **Home**: Welcome message with navigation cards
- **About**: Personal biography with profile picture
- **Resume**: Detailed professional experience and education
- **Projects**: Showcase of academic and professional projects
- **Contact**: Contact form with validation and social links

### Contact Form

The contact form includes:
- Server-side validation for all fields
- Client-side JavaScript validation
- Password strength requirements
- Email format validation
- Success/error message display

### Responsive Design

- Mobile-first CSS approach
- Hamburger menu for mobile devices
- Flexible grid layouts
- Optimized typography and spacing

## Customization

### Adding New Pages

1. Create a new template in `templates/`
2. Add a route in `app.py`
3. Update navigation in `base.html`

### Modifying Styles

Edit `static/styles.css` to customize:
- Colors and typography
- Layout and spacing
- Animations and transitions
- Mobile responsiveness

### Updating Content

- **Personal Information**: Update templates directly
- **Projects**: Modify `templates/projects.html`
- **Resume**: Edit `templates/resume.html`
- **About**: Update `templates/about.html`

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Templates**: Jinja2 templating engine
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern features
- **Icons**: Unicode emoji icons

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

This project is for educational and portfolio purposes.

## Contact

For questions or collaboration opportunities:
- Email: sgaladim@iu.edu
- LinkedIn: [seyra-r-galadima](https://www.linkedin.com/in/seyra-r-galadima/)
- GitHub: [sgaladim](https://github.com/sgaladim/)
