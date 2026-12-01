from django.shortcuts import render, get_object_or_404
from django.utils.timezone import now

from .models import Post, Category

POSTS_PER_PAGE = 5


def get_published_posts():
    """
    Базовый queryset опубликованных постов.

    Отбирает посты, которые опубликованы, у которых
    категория опубликована; и дата публикации не позже текущего момента.
    Сразу подтягивает связанные объекты (author, category, location),
    чтобы избежать N+1 запросов при обращении к ним в шаблонах.
    """
    return Post.objects.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=now(),
    ).select_related('author', 'category', 'location')


def index(request):
    """
    Главная страница блога.

    Показывает 5 последних опубликованных постов,
    которые опубликованы, у которых
    категория опубликована и дата публикации не позже
    текущего момента.
    Сортировка по убыванию даты публикации.
    """
    post_list = get_published_posts()[:POSTS_PER_PAGE]
    context = {
        'post_list': post_list
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """
    Страница отдельного поста.

    Возвращает пост по его pk, если он опубликован, его категория
    опубликована, а дата публикации уже наступила. В противном случае — 404.
    """
    post = get_object_or_404(get_published_posts(), pk=post_id)
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    """
    Страница категории.

    Показывает все опубликованные посты выбранной категории
    (по slug), дата публикации которых уже наступила.
    Если категория не найдена или не опубликована — 404.
    """
    category = get_object_or_404(Category,
                                 slug=category_slug, is_published=True)
    post = get_published_posts().filter(category=category)
    context = {
        'category': category,
        'post_list': post
    }
    return render(
        request,
        'blog/category.html',
        context
    )
