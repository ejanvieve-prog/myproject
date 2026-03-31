from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage


def home(request):
    context = {
        'name': 'Genevieve Garsula',
        'title': 'Python Developer & IT Student',
        'university': 'Negros Oriental State University',
        'email': 'ejanvieve@gmail.com',
        'skills': [
            {'name': 'Python', 'level': 85, 'icon': '🐍'},
            {'name': 'Django', 'level': 75, 'icon': '🌐'},
            {'name': 'HTML & CSS', 'level': 80, 'icon': '🎨'},
            {'name': 'Web Development', 'level': 70, 'icon': '💻'},
            {'name': 'Problem Solving', 'level': 88, 'icon': '🧩'},
            {'name': 'Git & Version Control', 'level': 65, 'icon': '🔧'},
        ],
        'certifications': [
            {
                'title': 'Python Skill Up',
                'issuer': 'GeeksforGeeks × NationSkillUp',
                'year': '2024',
                'description': 'Completed Python fundamentals including data structures, OOP, and scripting.',
                'image': 'portfolio/images/certificate.jpg',
                'badge': '🏅',
            },
            {
                'title': 'Python Fundamentals',
                'issuer': 'Online Course',
                'year': '2024',
                'description': 'Core Python programming concepts, syntax, and best practices.',
                'image': None,
                'badge': '📜',
            },
            {
                'title': 'Django Basics & Web Development',
                'issuer': 'Self-paced Tutorials',
                'year': '2024',
                'description': 'Django framework, MVC architecture, REST APIs, and web deployment.',
                'image': None,
                'badge': '🌐',
            },
        ],
        'projects': [
            {
                'title': 'Portfolio Website',
                'description': 'A professional Django-powered portfolio website with responsive design, contact form, and dynamic content management.',
                'tech': ['Python', 'Django', 'HTML/CSS', 'JavaScript'],
                'icon': '🖥️',
            },
            {
                'title': 'Python CLI Tools',
                'description': 'Command-line utility scripts for file management, data processing, and automation tasks built with Python.',
                'tech': ['Python', 'CLI', 'Automation'],
                'icon': '⚙️',
            },
            {
                'title': 'Web Development Practice',
                'description': 'Hands-on Django projects exploring CRUD operations, user authentication, and database management.',
                'tech': ['Django', 'SQLite', 'Bootstrap'],
                'icon': '🚀',
            },
        ],
    }
    return render(request, 'portfolio/index.html', context)


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        if name and email and subject and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message_text
            )
            messages.success(request, 'Your message has been sent successfully! I will get back to you soon.')
        else:
            messages.error(request, 'Please fill in all required fields.')

        return redirect('home')

    return redirect('home')
