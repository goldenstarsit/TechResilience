from django import forms
from django.contrib import admin
from django.core.exceptions import ValidationError

from .models import Post, Category, Tag


class CategoryAdminForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = '__all__'

    def clean_name(self):
        name = self.cleaned_data['name']

        if Category.objects.filter(
            name__iexact=name
        ).exclude(pk=self.instance.pk).exists():
            raise ValidationError(
                'A category with this name already exists.'
            )

        return name

    def clean_slug(self):
        slug = self.cleaned_data['slug']

        if Category.objects.filter(
            slug__iexact=slug
        ).exclude(pk=self.instance.pk).exists():
            raise ValidationError(
                'A category with this slug already exists.'
            )

        return slug


class TagAdminForm(forms.ModelForm):

    class Meta:
        model = Tag
        fields = '__all__'

    def clean_name(self):
        name = self.cleaned_data['name']

        if Tag.objects.filter(
            name__iexact=name
        ).exclude(pk=self.instance.pk).exists():
            raise ValidationError(
                'A tag with this name already exists.'
            )

        return name

    def clean_slug(self):
        slug = self.cleaned_data['slug']

        if Tag.objects.filter(
            slug__iexact=slug
        ).exclude(pk=self.instance.pk).exists():
            raise ValidationError(
                'A tag with this slug already exists.'
            )

        return slug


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
    form = CategoryAdminForm
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    form = TagAdminForm
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
