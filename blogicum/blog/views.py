from django.shortcuts import render, get_object_or_404
from .models import Post, Category
from datetime import datetime


def index(request):
    post_list = Post.objects.filter(is_published=True,
                                    category__is_published=True,
                                    pub_date__lte=datetime.now()).order_by(
                                        '-pub_date')[:5]
    context = {
        'post_list': post_list
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    post = get_object_or_404(
        Post.objects.filter(
            is_published=True,
            pub_date__lte=datetime.now(),
            category__is_published=True
        ),
        pk=post_id
    )
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    category = get_object_or_404(Category,
                                 slug=category_slug, is_published=True)
    post = Post.objects.filter(category=category,
                               is_published=True,
                               pub_date__lte=datetime.now())
    context = {
        'category': category,
        'post_list': post
    }
    return render(
        request,
        'blog/category.html',
        context
    )
