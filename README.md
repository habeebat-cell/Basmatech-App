Basmatech -- Electrical Services Booking and Management Platform
Video Demo: [https://youtu.be/T3FwvCU5s4U]

Overview
Basmatech is a full-stack electrical services booking and management
platform designed for a real electrical services business. Rather than
functioning as only a static business website, the application combines
a public-facing website with customer authentication, service requests,
appointment management, and a separate staff dashboard for managing
those requests.
Visitors can learn about Basmatech, browse the electrical services
offered, view completed projects, read about the business, and submit
enquiries through the contact page. Registered customers can submit
service requests containing details about the electrical work they need,
their property, location, preferred appointment time, and urgency. They
can then track the progress of their requests and view confirmed
appointment information from their personal dashboard.
Staff have a separate dashboard where they can review incoming requests,
search and filter them, identify urgent requests, accept or decline
requests, confirm appointments, update job statuses, and add
administrative notes. The application therefore represents a complete
customer-to-business workflow rather than a collection of disconnected
pages.

Features
Public Website
•	Responsive homepage with business information and calls to action.
•	About page containing business information and mission/vision
content.
•	Services page with database-driven electrical services.
•	Projects page displaying completed electrical work.
•	Contact page and contact form.
•	Database-driven business contact information, business hours, and
service areas.
•	Featured projects displayed on the homepage.
•	Responsive mobile navigation.
•	Custom responsive styling without Bootstrap.
Customer
•	Customer registration and authentication.
•	Customer profile containing full name, email address, and phone
number.
•	Service request submission.
•	Selection of electrical service required.
•	Property type and location information.
•	Preferred appointment date and time.
•	Normal or urgent request classification.
•	Personal customer dashboard.
•	Request status tracking.
•	Individual service-request details page.
•	Confirmed appointment information.
•	Ability to cancel a request while it is still Pending.
Staff
•	Separate staff dashboard.
•	Dashboard statistics for service requests.
•	Search by customer username.
•	Filtering by request status.
•	Filtering by urgency.
•	Live request filtering without a page reload.
•	Detailed request-management interface.
•	Accept or decline service requests.
•	Confirm appointment dates and times.
•	Update service-request status.
•	Add administrative notes.
•	Manage services, projects, site settings, and other database content
through Django Admin.
Technical
•	Django authentication and staff permissions.
•	Relational database models.
•	Server-side and client-side validation.
•	Database-driven public content managed through Django Admin.
•	Custom CSS rather than a CSS framework.
•	Vanilla JavaScript for client-side interactions.
•	Responsive design for mobile, tablet, and desktop.
Core Workflow

The main customer-to-electrician workflow is:
1.	A visitor browses the available electrical services.
2.	The customer creates an account or logs in.
3.	The customer submits a service request.
4.	The request is saved to the database with a Pending status.
5.	Staff review the request from the staff dashboard.
6.	Staff accept or decline the request.
7.	An accepted request can receive a confirmed appointment date and
time.
8.	Confirming an appointment automatically changes the request status
to Scheduled.
9.	Staff can subsequently change the request to In Progress and then
Completed.
10.	The customer can view the updated status and confirmed appointment
information from their dashboard.
Distinctiveness and Complexity
Basmatech is a full-stack service-business management application
designed around a real electrical services workflow. It is neither a
social network nor an e-commerce site, the two categories specifically
excluded from the final project requirements. Instead, the application
models the interaction between customers who need professional
electrical work and the business responsible for reviewing, scheduling,
and completing those requests. Its complexity comes from several systems
working together: authentication, role-based permissions, relational
database models, request state transitions, appointment logic,
database-driven content, server-side validation, client-side JavaScript,
and responsive interfaces.
A central part of the project is its service-request workflow. Each
request moves through seven possible statuses: Pending, Accepted,
Scheduled, In Progress, Completed, Declined, and Cancelled.
These statuses are not simply labels displayed in the interface. The
application contains rules controlling which users can perform
particular actions. A customer can only cancel their own request and
only while it is still Pending. Staff are responsible for accepting,
declining, scheduling, and progressing requests. Confirming an
appointment also contains derived business logic: when staff save a
confirmed appointment date and time, the request automatically changes
to Scheduled. This means staff do not have to remember to change the
status separately, and the status remains consistent with the
information stored on the request.
I also made a deliberate data-modeling decision concerning appointments.
I considered creating a separate Appointment model, but Phase 1 does
not require rescheduling history, multiple appointments, or a separate
appointment lifecycle. A service request therefore stores its confirmed
appointment date, time, and note directly on the ServiceRequest model.
This keeps the data model appropriately scoped to the current
requirements instead of introducing an additional relationship without a
present use case. A separate Appointment model with rescheduling
history is a possible future extension if the application later needs to
support multiple appointments or a more advanced scheduling system.
The application provides two genuinely different user experiences rather
than using one dashboard with conditional buttons. Customers and staff
have separate dashboards, separate templates, and different permitted
actions. Customers can only view their own service requests. This
restriction is enforced by filtering requests using request.user in
the relevant views, rather than simply hiding other users' requests in
the interface. Staff-only views are protected using user_passes_test
decorators that check is_staff. This makes authorization part of the
application's backend logic rather than relying on the front end to
provide security.
Another major part of the project's complexity is that almost the entire
public-facing website is database-driven. Instead of hardcoding the
homepage hero image, the "Why Choose Us" reasons, service icons,
business contact information, business hours, service areas, mission and
vision statements, these values are stored in the database and can be
managed through Django Admin. The SiteSettings model acts as a
centralized source for business information, while the custom context
processor makes this information available throughout the site's
templates without repeating the same database query in every view.
The WhyChooseReason model also contains an order field so that the
business owner can control the order in which reasons appear on the
homepage. Service icons can optionally be uploaded, while a default SVG
icon is used when no custom icon has been provided. This fallback
prevents incomplete content from creating broken-looking components on
the public site. Services and projects are also represented as database
models, allowing the business content to be changed without modifying
the templates themselves.
JavaScript is used for actual functionality rather than only visual
effects. The service request form performs client-side validation of
required fields and rejects a preferred appointment date in the past
before the form is submitted. This provides immediate feedback to the
customer. The staff dashboard also uses vanilla JavaScript with data-*
attributes on request cards to filter visible requests by status and
urgency as the user types or changes a dropdown, without requiring
another server request. JavaScript also controls the mobile navigation,
allowing the full navigation, login action, and service-request button
to collapse behind a hamburger menu on smaller screens.
I deliberately chose not to use Bootstrap, even though it appeared in
the original project planning brief. Instead, I wrote the CSS myself so
that the site could have a visual identity designed specifically for
Basmatech rather than looking like a recognizable framework template.
The stylesheet uses custom properties for consistent colours and
typography, responsive card layouts, reusable component styles, forms,
buttons, navigation, and status badges. The status badges also use a
separate colour palette from the primary brand colours, so an urgent
status or completed status can be recognized without competing visually
with the main "Request a Service" call to action.
Together, these features make the project more than a CRUD application.
It combines a public business website, authenticated users, role-based
access control, database-backed content management, a multi-stage
service workflow, appointment confirmation logic, staff management
tools, client-side interaction, and responsive design into a single
Django application.
What's Contained in Each File
capstone/ --- Contains the main project configuration.
settings.py holds the custom template directory, media file settings,
and the registered context processor. urls.py is the root URL
configuration, routing to each application and serving uploaded media
during development. templates/base.html is the shared site shell
containing the header, mobile hamburger navigation, and footer that
other templates extend.
core/ --- Contains the public-facing pages and site-wide settings.
models.py defines SiteSettings and WhyChooseReason. views.py
handles the Home, About, Services, Projects, and Contact pages.
context_processors.py makes SiteSettings available throughout the
templates. The templates are home.html, about.html, services.html,
projects.html, and contact.html.
accounts/ --- Handles customer authentication and profiles.
models.py defines CustomerProfile, which is linked one-to-one with
Django's built-in User model. forms.py contains RegisterForm,
which extends Django's UserCreationForm to collect the customer's full
name, email address, and phone number. views.py handles registration
by creating a User and CustomerProfile together. Login and logout
use Django's built-in class-based authentication views. The templates
are register.html and login.html.
services/ --- Defines the electrical services available on the
website. models.py defines Service, containing the service name,
description, category, active status, and optional uploaded icon. When
an icon has not been uploaded, the interface uses an SVG fallback.
projects/ --- Defines the completed-work portfolio. models.py
defines Project, containing the project title, category, description,
uploaded image, and a featured flag that controls whether the project
appears in the featured-project section on the homepage.
service_requests/ --- Contains the core service-request
functionality. models.py defines ServiceRequest, connecting the
customer and selected service with the location, property details,
urgency, request status, preferred appointment information, confirmed
appointment information, and administrative notes. forms.py contains
ServiceRequestForm, including server-side validation against past
dates, and AppointmentConfirmForm for confirming appointment
information. views.py separates customer-facing functionality from
staff-facing request-management functionality. Customer views handle
submitting requests, viewing the dashboard, viewing individual requests,
and cancelling pending requests. Staff views handle the staff dashboard,
filtering, request details, accepting or declining requests, updating
statuses, confirming appointments, and adding notes. The templates are
request_form.html, customer_dashboard.html, request_detail.html,
admin_dashboard.html, and admin_request_detail.html.
core/static/core/css/base.css --- Contains all custom site
styling, including design tokens, typography, buttons, cards, forms,
navigation, status badges, responsive layouts, and mobile-navigation
rules.
How to Run the Application
1.	Clone the repository and navigate into the project folder.
2.	Create and activate a virtual environment:
Windows
python -m venv venv
venv\Scripts\activate
macOS/Linux
python -m venv venv
source venv/bin/activate
3.	Install the required Python packages:
pip install -r requirements.txt
4.	Apply the database migrations:
python manage.py migrate
5.	Create a superuser account:
python manage.py createsuperuser
6.	Run the development server:
python manage.py runserver
7.	Visit http://127.0.0.1:8000/ in a browser to access the
application.
Django Admin is available at http://127.0.0.1:8000/admin/.
The project uses SQLite for development, so no separate database server
is required.
Additional Information
The application is currently scoped as Phase 1 of a larger potential
platform. The submitted version focuses on the complete
customer-to-electrician service-request workflow rather than attempting
to implement every possible feature of a commercial service platform.
Features intentionally outside the scope of this version include online
payments, invoices, estimate or quotation generation, automated email or
SMS notifications, automated WhatsApp notifications, customer reviews,
image uploads for service requests, in-app messaging, multiple
electricians, job assignment between electricians, live location
tracking, calendar integration, advanced analytics, revenue tracking,
and rescheduling history.
These are not missing requirements from Phase 1. They are possible
future extensions that would require additional models, workflows,
permissions, and business logic. For example, supporting multiple
electricians and rescheduling would provide a stronger reason to
introduce a separate Appointment model in a later version.
For testing the complete customer-to-electrician workflow, first
register a new customer account and submit a service request. Then log
in using a staff or superuser account and visit /requests/manage/ to
review the submitted request. Staff can accept or decline the request
and, for an accepted request, confirm an appointment. Confirming an
appointment automatically changes the request status to Scheduled. The
customer's dashboard will then reflect the updated status and
appointment information.
All names, contact details, and photographs currently included in the
database are placeholder or seed data rather than the real client's
private information, since this repository and its accompanying video
are public as part of the course submission. The eventual client-facing
version of the website will use the business's genuine information
separately.
The application uses Django's built-in authentication system and SQLite
during development. Uploaded media, including the hero image, service
icons, and project images, are handled through Django's media
configuration.
The project was designed to demonstrate not only the ability to create
individual Django pages and models, but also the ability to connect
those pieces into a realistic full-stack workflow with authentication,
permissions, database relationships, business rules, content management,
JavaScript interactions, and responsive front-end design.

