from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Post, Category, Tag
from .admin import CategoryAdminForm, TagAdminForm


User = get_user_model()


class PostModelTests(TestCase):

    def setUp(self):
        self.author = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )

        self.post = Post.objects.create(
            title='Test Article',
            slug='test-article',
            author=self.author,
            content='This is test content.'
        )

    def test_post_default_status_is_draft(self):
        self.assertEqual(self.post.status, 'draft')

    def test_post_string_representation(self):
        self.assertEqual(str(self.post), 'Test Article')


class CategoryModelTests(TestCase):

    def test_category_string_representation(self):
        category = Category.objects.create(
            name='Artificial Intelligence',
            slug='artificial-intelligence'
        )
        self.assertEqual(str(category), 'Artificial Intelligence')


class TagModelTests(TestCase):

    def test_tag_string_representation(self):
        tag = Tag.objects.create(
            name='Python',
            slug='python'
        )
        self.assertEqual(str(tag), 'Python')


class PostViewTests(TestCase):

    def setUp(self):
        self.author = User.objects.create_user(
            username='viewtestuser',
            password='testpassword123'
        )

        self.published_post = Post.objects.create(
            title='Published Test Article',
            slug='published-test-article',
            author=self.author,
            content='Published article content.',
            status='published'
        )

        self.draft_post = Post.objects.create(
            title='Draft Test Article',
            slug='draft-test-article',
            author=self.author,
            content='Draft article content.',
            status='draft'
        )

    def test_homepage_returns_200(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_homepage_shows_published_posts(self):
        response = self.client.get('/')
        self.assertContains(response, 'Published Test Article')

    def test_homepage_hides_draft_posts(self):
        response = self.client.get('/')
        self.assertNotContains(response, 'Draft Test Article')

    def test_published_article_detail_returns_200(self):
        response = self.client.get(
            f'/article/{self.published_post.slug}/'
        )
        self.assertEqual(response.status_code, 200)

    def test_draft_article_detail_returns_404(self):
        response = self.client.get(
            f'/article/{self.draft_post.slug}/'
        )
        self.assertEqual(response.status_code, 404)


class SearchViewTests(TestCase):

    def setUp(self):
        self.author = User.objects.create_user(
            username='searchtestuser',
            password='testpassword123'
        )

        Post.objects.create(
            title='Python Programming Guide',
            slug='python-programming-guide',
            author=self.author,
            content='Learn Django and Python development.',
            status='published'
        )

        Post.objects.create(
            title='Web Development Guide',
            slug='web-development-guide',
            author=self.author,
            content='Learn advanced Python techniques.',
            status='published'
        )

        Post.objects.create(
            title='Draft Python Tutorial',
            slug='draft-python-tutorial',
            author=self.author,
            content='Python draft content.',
            status='draft'
        )

    def test_search_by_title(self):
        response = self.client.get('/search/?q=Python')
        self.assertContains(response, 'Python Programming Guide')

    def test_search_by_content(self):
        response = self.client.get('/search/?q=Django')
        self.assertContains(response, 'Python Programming Guide')

    def test_search_hides_draft_posts(self):
        response = self.client.get('/search/?q=Python')
        self.assertNotContains(response, 'Draft Python Tutorial')

    def test_empty_search_shows_published_posts(self):
        response = self.client.get('/search/')
        self.assertContains(response, 'Python Programming Guide')
        self.assertContains(response, 'Web Development Guide')
        self.assertNotContains(response, 'Draft Python Tutorial')


class CategoryViewTests(TestCase):

    def setUp(self):
        self.author = User.objects.create_user(
            username='categorytestuser',
            password='testpassword123'
        )

        self.category = Category.objects.create(
            name='Artificial Intelligence',
            slug='artificial-intelligence'
        )

        self.published_post = Post.objects.create(
            title='Published AI Article',
            slug='published-ai-article',
            author=self.author,
            content='Published AI content.',
            category=self.category,
            status='published'
        )

        Post.objects.create(
            title='Draft AI Article',
            slug='draft-ai-article',
            author=self.author,
            content='Draft AI content.',
            category=self.category,
            status='draft'
        )

    def test_category_page_shows_published_posts(self):
        response = self.client.get(
            '/category/artificial-intelligence/'
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Published AI Article')

    def test_category_page_hides_draft_posts(self):
        response = self.client.get(
            '/category/artificial-intelligence/'
        )
        self.assertNotContains(response, 'Draft AI Article')

    def test_category_page_displays_description(self):
        self.category.description = (
            'Explore Artificial Intelligence articles and insights.'
        )
        self.category.save(update_fields=['description'])

        response = self.client.get(
            '/category/artificial-intelligence/'
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Explore Artificial Intelligence articles and insights.'
        )

    def test_invalid_category_returns_404(self):
        response = self.client.get('/category/invalid-category/')
        self.assertEqual(response.status_code, 404)


class TagViewTests(TestCase):

    def setUp(self):
        self.author = User.objects.create_user(
            username='tagtestuser',
            password='testpassword123'
        )

        self.tag = Tag.objects.create(
            name='Python',
            slug='python'
        )

        self.published_post = Post.objects.create(
            title='Published Python Article',
            slug='published-python-article',
            author=self.author,
            content='Published Python content.',
            status='published'
        )
        self.published_post.tags.add(self.tag)

        draft_post = Post.objects.create(
            title='Draft Python Article',
            slug='draft-python-article',
            author=self.author,
            content='Draft Python content.',
            status='draft'
        )
        draft_post.tags.add(self.tag)

    def test_tag_page_shows_published_posts(self):
        response = self.client.get('/tag/python/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Published Python Article')

    def test_tag_page_hides_draft_posts(self):
        response = self.client.get('/tag/python/')
        self.assertNotContains(response, 'Draft Python Article')

    def test_invalid_tag_returns_404(self):
        response = self.client.get('/tag/invalid-tag/')
        self.assertEqual(response.status_code, 404)


class PaginationViewTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        author = User.objects.create_user(
            username='paginationuser',
            password='testpassword123'
        )

        Post.objects.bulk_create([
            Post(
                title=f'Pagination Article {i}',
                slug=f'pagination-article-{i}',
                author=author,
                content=f'Content for article {i}.',
                status='published'
            )
            for i in range(1, 13)
        ])

    def test_first_page_contains_ten_articles(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['posts']), 10)

    def test_second_page_contains_remaining_articles(self):
        response = self.client.get('/?page=2')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['posts']), 2)

    def test_invalid_page_returns_last_page(self):
        response = self.client.get('/?page=999')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['page_obj'].number, 2)
        self.assertEqual(len(response.context['posts']), 2)


class RobotsTxtTests(TestCase):

    def test_robots_txt_returns_valid_content(self):
        response = self.client.get('/robots.txt')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'User-agent: *')
        self.assertContains(response, 'Allow: /')
        self.assertContains(response, 'Sitemap:')


class SitemapTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        author = User.objects.create_user(
            username='sitemapuser',
            password='testpassword123'
        )

        Post.objects.create(
            title='Published Sitemap Article',
            slug='published-sitemap-article',
            author=author,
            content='Published content.',
            status='published'
        )

        Post.objects.create(
            title='Draft Sitemap Article',
            slug='draft-sitemap-article',
            author=author,
            content='Draft content.',
            status='draft'
        )

    def test_sitemap_returns_200(self):
        response = self.client.get('/sitemap.xml')

        self.assertEqual(response.status_code, 200)

    def test_sitemap_contains_published_article(self):
        response = self.client.get('/sitemap.xml')

        self.assertContains(response, 'published-sitemap-article')

    def test_sitemap_excludes_draft_article(self):
        response = self.client.get('/sitemap.xml')

        self.assertNotContains(response, 'draft-sitemap-article')


class ArticleMetadataTests(TestCase):

    def setUp(self):
        author = User.objects.create_user(
            username='metadatauser',
            password='testpassword123'
        )

        self.post = Post.objects.create(
            title='SEO Testing Article',
            slug='seo-testing-article',
            author=author,
            content='Article content for SEO testing.',
            status='published',
            seo_title='Custom SEO Title',
            meta_description='Custom SEO description for testing.'
        )

    def test_seo_title_is_displayed(self):
        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(
            response,
            '<title>Custom SEO Title | TechResilience</title>',
            html=True
        )

    def test_meta_description_is_displayed(self):
        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(
            response,
            'Custom SEO description for testing.'
        )

    def test_open_graph_metadata_is_displayed(self):
        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(response, 'property="og:type"')
        self.assertContains(response, 'content="article"')
        self.assertContains(response, 'property="og:title"')
        self.assertContains(response, 'SEO Testing Article')

    def test_article_json_ld_is_displayed(self):
        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(response, '"@type": "Article"')
        self.assertContains(response, '"@type": "BreadcrumbList"')
        self.assertContains(response, '"headline": "SEO Testing Article"')


class CanonicalAndRobotsMetaTests(TestCase):

    def setUp(self):
        author = User.objects.create_user(
            username='canonicaluser',
            password='testpassword123'
        )

        self.post = Post.objects.create(
            title='Canonical Testing Article',
            slug='canonical-testing-article',
            author=author,
            content='Content for canonical testing.',
            status='published'
        )

    def test_article_has_correct_canonical_url(self):
        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(
            response,
            f'<link rel="canonical" href="http://testserver/article/{self.post.slug}/">',
            html=True
        )

    def test_canonical_url_excludes_tracking_parameters(self):
        response = self.client.get(
            f'/article/{self.post.slug}/?utm_source=google'
        )

        self.assertContains(
            response,
            f'<link rel="canonical" href="http://testserver/article/{self.post.slug}/">',
            html=True
        )

    def test_article_has_index_follow_robots_meta(self):
        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(
            response,
            '<meta name="robots" content="index, follow">',
            html=True
        )

    def test_search_page_has_noindex_follow_robots_meta(self):
        response = self.client.get('/search/?q=python')

        self.assertContains(
            response,
            '<meta name="robots" content="noindex, follow">',
            html=True
        )


class XSSProtectionTests(TestCase):

    def setUp(self):
        author = User.objects.create_user(
            username='xssuser',
            password='testpassword123'
        )

        self.post = Post.objects.create(
            title='XSS Security Testing',
            slug='xss-security-testing',
            author=author,
            content='',
            status='published'
        )

    def test_script_tags_are_removed(self):
        self.post.content = (
            '<p>Safe text</p>'
            '<script>alert("xss")</script>'
        )
        self.post.save()

        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(response, 'Safe text')
        self.assertNotContains(response, '<script>')
        self.assertNotContains(response, 'alert("xss")')

    def test_javascript_urls_are_removed(self):
        self.post.content = (
            '<a href="javascript:alert(1)">Unsafe link</a>'
        )
        self.post.save()

        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(response, 'Unsafe link')
        self.assertNotContains(response, 'javascript:alert(1)')

    def test_inline_event_handlers_are_removed(self):
        self.post.content = (
            '<p onclick="alert(1)">Safe paragraph</p>'
        )
        self.post.save()

        response = self.client.get(
            f'/article/{self.post.slug}/'
        )

        self.assertContains(response, 'Safe paragraph')
        self.assertNotContains(response, 'onclick=')


class CSPHeaderTests(TestCase):

    def test_csp_report_only_header_exists(self):
        response = self.client.get('/')

        self.assertIn(
            'Content-Security-Policy-Report-Only',
            response.headers
        )

    def test_csp_policy_contains_expected_directives(self):
        response = self.client.get('/')

        csp = response.headers.get(
            'Content-Security-Policy-Report-Only',
            ''
        )

        self.assertIn("default-src 'self'", csp)
        self.assertIn("script-src 'self'", csp)
        self.assertIn("style-src 'self'", csp)
        self.assertIn("object-src 'none'", csp)
        self.assertIn("frame-ancestors 'none'", csp)


class HTTPSecurityHeadersTests(TestCase):

    def test_x_frame_options_is_deny(self):
        response = self.client.get('/')
        self.assertEqual(
            response.headers.get('X-Frame-Options'),
            'DENY'
        )

    def test_x_content_type_options_is_nosniff(self):
        response = self.client.get('/')
        self.assertEqual(
            response.headers.get('X-Content-Type-Options'),
            'nosniff'
        )

    def test_referrer_policy_is_same_origin(self):
        response = self.client.get('/')
        self.assertEqual(
            response.headers.get('Referrer-Policy'),
            'same-origin'
        )

class PostCategoryTagRelationshipTests(TestCase):

    def setUp(self):
        self.author = User.objects.create_user(
            username='relationshiptestuser',
            password='testpassword123'
        )
        self.category = Category.objects.create(
            name='Artificial Intelligence',
            slug='artificial-intelligence'
        )
        self.tag_one = Tag.objects.create(
            name='Python',
            slug='python'
        )
        self.tag_two = Tag.objects.create(
            name='Django',
            slug='django'
        )
        self.post = Post.objects.create(
            title='Relationship Test Article',
            slug='relationship-test-article',
            author=self.author,
            content='Relationship test content.',
            category=self.category
        )

    def test_post_category_relationship(self):
        self.assertEqual(self.post.category, self.category)
        self.assertIn(self.post, self.category.posts.all())

    def test_post_multiple_tags_relationship(self):
        self.post.tags.add(self.tag_one, self.tag_two)
        self.assertEqual(self.post.tags.count(), 2)
        self.assertIn(self.post, self.tag_one.posts.all())
        self.assertIn(self.post, self.tag_two.posts.all())


class CategoryAdminFormTests(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name='Artificial Intelligence',
            slug='artificial-intelligence'
        )

    def test_duplicate_name_case_insensitive_is_rejected(self):
        form = CategoryAdminForm(data={
            'name': 'ARTIFICIAL INTELLIGENCE',
            'slug': 'new-category',
            'description': ''
        })
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_duplicate_slug_case_insensitive_is_rejected(self):
        form = CategoryAdminForm(data={
            'name': 'Machine Learning',
            'slug': 'ARTIFICIAL-INTELLIGENCE',
            'description': ''
        })
        self.assertFalse(form.is_valid())
        self.assertIn('slug', form.errors)

    def test_existing_category_can_be_edited_without_duplicate_error(self):
        form = CategoryAdminForm(
            data={
                'name': self.category.name,
                'slug': self.category.slug,
                'description': ''
            },
            instance=self.category
        )
        self.assertTrue(form.is_valid(), form.errors)


class TagAdminFormTests(TestCase):

    def setUp(self):
        self.tag = Tag.objects.create(
            name='Python',
            slug='python'
        )

    def test_duplicate_name_case_insensitive_is_rejected(self):
        form = TagAdminForm(data={
            'name': 'PYTHON',
            'slug': 'new-tag'
        })
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)

    def test_duplicate_slug_case_insensitive_is_rejected(self):
        form = TagAdminForm(data={
            'name': 'Django',
            'slug': 'PYTHON'
        })
        self.assertFalse(form.is_valid())
        self.assertIn('slug', form.errors)

    def test_existing_tag_can_be_edited_without_duplicate_error(self):
        form = TagAdminForm(
            data={
                'name': self.tag.name,
                'slug': self.tag.slug
            },
            instance=self.tag
        )
        self.assertTrue(form.is_valid(), form.errors)
