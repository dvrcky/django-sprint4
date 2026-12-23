from django.contrib import admin
from django.contrib.auth.models import Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Category, Comment, Location, Post, User

admin.site.unregister(User)


class PublishedActionsMixin:
    actions = (
        'make_published',
        'make_unpublished',
        'delete_selected',
    )
    list_per_page = 12

    @admin.action(description='Опубликовать выбранные объекты')
    def make_published(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(
        description='Снять с публикации выбранные объекты'
    )
    def make_unpublished(self, request, queryset):
        queryset.update(is_published=False)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('id', 'username', 'email', 'first_name',
                    'last_name', 'posts_count')
    search_fields = ('username', 'email')
    list_filter = ('username', 'email')
    list_display_links = ('username', 'id')
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Личная информация', {'fields': ('first_name', 'last_name')})
    )
    list_per_page = 12
    actions = ('activate_users', 'deactivate_users', 'delete_selected')

    @admin.display(description='Постов у пользователя')
    def posts_count(self, obj):
        return obj.posts.count()

    @admin.action(description='Активировать выбранных пользователей')
    def activate_users(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description='Деактивировать выбранных пользователей')
    def deactivate_users(self, request, queryset):
        queryset.update(is_active=False)


@admin.register(Post)
class PostAdmin(PublishedActionsMixin, admin.ModelAdmin):
    search_fields = ('text', )
    list_display = ('id', 'title', 'author', 'text', 'category',
                    'pub_date', 'location', 'is_published', 'created_at')
    list_display_links = ('title',)
    list_editable = ('category', 'is_published', 'location')
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


@admin.register(Category)
class CategoryAdmin(PublishedActionsMixin, admin.ModelAdmin):
    search_fields = ('title', )
    list_display = ('pk', 'title', 'description', 'slug',
                    'is_published', 'created_at')
    list_editable = ('slug', 'is_published')
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    search_fields = ('text', )
    list_display = ('id', 'author', 'post', 'text', 'created_at')
    list_display_links = ('text', )
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'
    list_per_page = 12
    actions = ('delete_selected',)


@admin.register(Location)
class LocationAdmin(PublishedActionsMixin, admin.ModelAdmin):
    search_fields = ('name', )
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published', )
    list_filter = ('created_at', )
    empty_value_display = '-пусто-'


admin.site.unregister(Group)
