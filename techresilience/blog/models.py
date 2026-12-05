from django.conf import settings
from django.db import models
from django.db.models.functions import Lower

class Post(models.Model):

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=200)
    seo_title = models.CharField(
        max_length=70,
        blank=True,
        help_text='SEO title (maximum 70 characters).'
    )
    slug = models.SlugField(
        max_length=200,
        unique=True
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blog_posts'
    )

    content = models.TextField()
    meta_description = models.CharField(
        max_length=160,
        blank=True,
        help_text='SEO description (maximum 160 characters).'
    )
    featured_image = models.ImageField(
        upload_to='articles/%Y/%m/',
        blank=True,
        null=True
    )
    featured_image_alt = models.CharField(
        max_length=250,
        blank=True,
        help_text='Descriptive alt text for the featured image.'
    )
    category = models.ForeignKey(
        'Category',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts'
    )

    tags = models.ManyToManyField(
        'Tag',
        blank=True,
        related_name='posts'
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='draft'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    published_at = models.DateTimeField(
        null=True,
        blank=True
    )
    scheduled_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='Date and time when this article should be automatically published.'
    )
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('post_detail', kwargs={'slug': self.slug})

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                name='unique_category_name_ci'
            ),
            models.UniqueConstraint(
                Lower('slug'),
                name='unique_category_slug_ci'
            ),
        ]

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=60, unique=True)

    class Meta:
        ordering = ['name']
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                name='unique_tag_name_ci'
            ),
            models.UniqueConstraint(
                Lower('slug'),
                name='unique_tag_slug_ci'
            ),
        ]

    def __str__(self):
        return self.name
