# CivicCare Issue Reporting System

A comprehensive Django web application for reporting and managing city issues efficiently.

## Features

- **User Management**
  - User registration and authentication
  - User profiles with personal information
  - Role-based access control

- **Issue Reporting**
  - Report new issues with detailed information
  - Auto-categorization of issues
  - Priority levels (Low, Medium, High, Critical)
  - Status tracking (Open, In Progress, Resolved, Closed)
  - Image attachments support
  - Location-based reporting

- **Department Management**
  - Multiple departments handling different categories
  - Team member management
  - Dashboard for department staff
  - Issue assignment to departments

- **Collaboration**
  - Comments and discussions on issues
  - Community engagement
  - Real-time updates

## Project Structure

```
civicCare/
├── manage.py
├── civicCare/          # Main project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/            # User authentication & profiles
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── reports/             # Issue reporting system
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── utils.py
│   └── urls.py
├── departments/         # Department management
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── templates/          # HTML templates
└── static/            # CSS, JS, Images
```

## Installation

1. **Create Virtual Environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

2. **Install Dependencies**
   ```bash
   pip install django pillow
   ```

3. **Run Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create Superuser**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Access Application**
   - Main Site: http://localhost:8000/
   - Admin Panel: http://localhost:8000/admin/

## Models

### UserProfile
- Extends Django User model
- Stores user roles, phone, address, city
- Profile picture support

### IssueReport
- Title, description, category
- Priority levels
- Status tracking
- Location with coordinates
- Image attachments
- Reporter information

### IssueCategory
- Predefined issue categories
- Custom icons for each category

### IssueComment
- Community discussions
- Author tracking
- Timestamps

### Department
- Department details
- Email and contact info
- Manager assignment
- Category association

### DepartmentMember
- Team member roles
- Join tracking

## Usage

1. **Register Account** - Create a new user account
2. **Report Issue** - Submit detailed issue reports
3. **Track Status** - Monitor your reported issues
4. **Comment** - Add comments and discussions
5. **Browse** - View all city issues
6. **Department Access** - Department staff can view assigned issues

## Technologies Used

- Django 4.0+
- Python 3.8+
- Bootstrap 5
- SQLite (default)
- Pillow (Image handling)

## Security Features

- User authentication
- CSRF protection
- SQL injection prevention
- XSS protection
- Secure password hashing

## Admin Interface

Access admin panel at `/admin/` to:
- Manage users and profiles
- Monitor issue reports
- Manage departments
- View statistics

## Future Enhancements

- Google Maps integration
- Real-time notifications
- Mobile app
- Advanced analytics
- AI-powered categorization
- Video support
- Multi-language support

## Support

For issues or questions, please contact: support@civiccare.com

## License

This project is licensed under the MIT License.
