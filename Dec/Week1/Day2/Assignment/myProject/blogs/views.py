
from django.shortcuts import render
from django.http import Http404


blogs = [
    {
        "id": 1,
        "title": "Exploring Beautiful Odisha",
        "author": "Adyashree",
        "category": "Travel",
        "date": "10 December 2026",
        "image": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=800",
        "short_description": "Discover the beauty of Odisha and its amazing destinations.",
        "content": "Odisha is a beautiful state with amazing beaches, temples, mountains and waterfalls. Exploring Odisha is a wonderful travel experience."
    },
    {
        "id": 2,
        "title": "A Beautiful Day at Puri Beach",
        "author": "Adyashree",
        "category": "Beach",
        "date": "11 December 2026",
        "image": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800",
        "short_description": "Enjoy the beautiful beach, sunset and sea waves.",
        "content": "Puri Beach is a wonderful destination to enjoy beautiful sunsets, sea waves and peaceful moments with friends and family."
    },
    {
        "id": 3,
        "title": "Mountain Adventure",
        "author": "Adyashree",
        "category": "Adventure",
        "date": "12 December 2026",
        "image": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800",
        "short_description": "Experience the beauty of mountains and nature.",
        "content": "Mountain trips are full of adventure and beautiful views. Fresh air, green forests and peaceful surroundings make every trip special."
    },
    {
        "id": 4,
        "title": "Beautiful Waterfalls",
        "author": "Adyashree",
        "category": "Nature",
        "date": "13 December 2026",
        "image": "https://images.unsplash.com/photo-1432405972618-c60b0225b8f9?w=800",
        "short_description": "Explore beautiful waterfalls and natural scenery.",
        "content": "Waterfalls are one of the most beautiful creations of nature. Their flowing water and peaceful surroundings make them perfect travel destinations."
    },
    {
        "id": 5,
        "title": "A Peaceful Nature Trip",
        "author": "Adyashree",
        "category": "Nature",
        "date": "14 December 2026",
        "image": "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=800",
        "short_description": "Spend some peaceful moments surrounded by nature.",
        "content": "Nature trips help us relax and enjoy beautiful landscapes, fresh air and peaceful environments."
    },
    {
        "id": 6,
        "title": "My Travel Memories",
        "author": "Adyashree",
        "category": "Travel Diary",
        "date": "15 December 2026",
        "image": "https://images.unsplash.com/photo-1476514525535-07fb3b4ae5f1?w=800",
        "short_description": "Collect beautiful memories from every journey.",
        "content": "Every journey gives us new experiences, beautiful memories and opportunities to explore different places and cultures."
    }
]


# Home Page
def home(request):
    return render(request, 'home.html', {'blogs': blogs})


# Blog Listing Page
def blog_list(request):
    return render(request, 'blogs.html', {'blogs': blogs})


# Blog Details Page
def blog_detail(request, blog_id):

    selected_blog = None

    for blog in blogs:
        if blog['id'] == blog_id:
            selected_blog = blog
            break

    if selected_blog is None:
        raise Http404("Blog not found")

    return render(request, 'details.html', {
        'blog': selected_blog
    })


