from django.contrib import admin
from .models import Post, Category, Tag


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'category',
        'status',
        'featured_image',
        'scheduled_at',
        'created_at',
        'display_tags',
    )

    list_filter = (
        'status',
        'category',
        'tags',
        'created_at',
        'scheduled_at',
    )

    search_fields = (
        'title',
        'content',
        'category__name',
        'tags__name',
    )

    prepopulated_fields = {'slug': ('title',)}

    filter_horizontal = ('tags',)

    @admin.display(description='Tags')
    def display_tags(self, obj):
        return ', '.join(tag.name for tag in obj.tags.all())


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
