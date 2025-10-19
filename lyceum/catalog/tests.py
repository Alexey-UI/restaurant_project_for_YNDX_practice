from http import HTTPStatus

from django.forms import ValidationError
from django.test import TestCase
from parameterized import parameterized

from catalog.models import Category, Item, Tag
from catalog.validators import ValidateMustContain


class CatalogURLTests(TestCase):
    def test_catalog_basic_endpoints(self):
        basic_endpoints = [
            ("/catalog/", HTTPStatus.OK, None),
            ("/catalog/1/", HTTPStatus.OK, None),
            ("/catalog/re/100/", HTTPStatus.OK, "100"),
            ("/catalog/converter/100/", HTTPStatus.OK, "100"),
        ]

        for url, expected_status_code, expected_content in basic_endpoints:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, expected_status_code)
                if expected_content is not None:
                    self.assertEqual(
                        response.content.decode(),
                        expected_content,
                    )

    def test_catalog_difficult_cases(self):
        bad_cases = [
            "0",
            "-0",
            "-100",
            "10.5",
            "1223gh12b12gh12",
            "&13345%45^",
            "6^^4$",
            "$123",
            "%50",
            "^10",
        ]

        for case in bad_cases:
            with self.subTest(case=case):
                response = self.client.get(f"/catalog/converter/{case}/")
                self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)

        normal_cases = ["010", "10010", "01", "1"]

        for case in normal_cases:
            with self.subTest(case=case):

                response = self.client.get(f"/catalog/converter/{case}/")

                if case in ["010", "01"]:
                    self.assertEqual(response.status_code, HTTPStatus.OK)
                    self.assertEqual(response.content.decode(), str(int(case)))
                else:
                    self.assertEqual(response.status_code, HTTPStatus.OK)
                    self.assertEqual(response.content.decode(), case)


# class SlugValidatorTests(TestCase):
#     @parameterized.expand(
#         [
#             ("correct-case"),
#             ("1-more_correct-case"),
#             ("12343__787"),
#         ],
#     )
#     def test_validator_correct_slugs(self, slug):
#         self.assertIsNone(slug_validator(slug))

#     @parameterized.expand(
#         [
#             ("не латиница"),
#             ("incorrect*&^%"),
#             ("s878+"),
#         ],
#     )
#     def test_validator_incorrect_slugs(self, slug):
#         with self.assertRaises(ValidationError):
#             slug_validator(slug)


class NecessaryWordsValidatorTests(TestCase):
    def setUp(self):
        self.validator = ValidateMustContain("превосходно", "роскошно")

        super(NecessaryWordsValidatorTests, self).setUp()

    @parameterized.expand(
        [
            ("бла бал превосходно лежит на полке."),
            ("6 пар в понедельник это роскошно!"),
        ],
    )
    def test_valid_texts(self, text):
        self.assertIsNone(self.validator(text))

    @parameterized.expand(
        [
            ("тут нет нужных слов"),
            ("суперпревосходно бла бла"),
        ],
    )
    def test_invalid_texts(self, text):
        with self.assertRaises(ValidationError):
            self.validator(text)


class CategoryTests(TestCase):
    def tearDown(self):
        Category.objects.all().delete()

        super(CategoryTests, self).tearDown()

    def test_correct_category_creating(self):
        category = Category.objects.create(
            name="Фрукты",
            slug="fruits",
            weight=100,
        )
        self.assertTrue(category.is_published)
        self.assertEqual(category.name, "Фрукты")
        self.assertEqual(category.slug, "fruits")
        self.assertEqual(category.weight, 100)

    @parameterized.expand(
        [
            (0),
            (100000),
        ],
    )
    def test_incorrect_weights(self, weight):
        category = Category(
            name="Некорректные веса",
            slug=f"testing_of_{weight}",
            weight=weight,
        )
        with self.assertRaises(ValidationError):
            category.full_clean()

    @parameterized.expand(
        [
            (1),
            (32767),
            (1234),
        ],
    )
    def test_correct_weights(self, weight):
        category = Category(
            name="Корректные веса",
            slug=f"testing_of_{weight}",
            weight=weight,
        )
        category.full_clean()

    def test_is_published_default_and_toggle(self):
        catalog_item = Category.objects.create(
            name="публикация",
            slug="publication",
        )
        self.assertTrue(catalog_item.is_published)
        catalog_item.is_published = False
        catalog_item.save()
        catalog_item.refresh_from_db()
        self.assertFalse(catalog_item.is_published)


class ItemTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Еда", slug="pie")
        self.tag = Tag.objects.create(name="готовое", slug="cooked")

        super(ItemTest, self).setUp()

    def tearDown(self):
        Item.objects.all().delete()
        Category.objects.all().delete()
        Tag.objects.all().delete()

        super(ItemTest, self).tearDown()

    def test_correct_item_creating(self):
        item = Item.objects.create(
            name="куртка",
            text="Описание превосходно",
            category=self.category,
        )
        item.tags.add(self.tag)
        item.full_clean()  # валидаторы должны откатать без ошибок
        self.assertEqual(item.tags.count(), 1)
        self.assertEqual(item.category.name, "Еда")


class NormalizedNameTest(TestCase):
    def tearDown(self):
        Category.objects.all().delete()
        Tag.objects.all().delete()

        super(NormalizedNameTest, self).tearDown()

    @parameterized.expand(
        [
            ("Фрукты", "фрукты"),
            ("  Фрукты  ", "фрукты"),
            ("ябЛОКО", "Яблоко"),
            ("Апельсин", " Апельсин "),
            ("!!!Яблоко!!!", ",Яблоко,,"),
            ("Сосиски.", "Cocиски!?"),
            ("Aкт", "Акт"),
            ("морковь 123", "морковь-123"),
        ],
    )
    def test_similar_names_error_raising(self, name1, name2):
        Category.objects.create(name=name1, slug="smt1")

        duplicated_category = Category(name=name2, slug="smt2")

        with self.assertRaises(ValidationError):
            duplicated_category.full_clean()

    @parameterized.expand(
        [
            ("Фрук   ты", "фрукты"),
            ("  фру кт ы  ", "фр  укты"),
            ("ябЛОКО", "Яблоко"),
            ("Банан", " Бaнaн "),
            ("Сосиски.", "Cocиски!?"),
            ("yes", "уеs"),
            ("морковь 123", "морковь-123"),
        ],
    )
    def test_tag_similar_names_error_raising(self, name1, name2):
        Tag.objects.create(name=name1, slug="smt1")

        duplicate = Tag(name=name2, slug="smt2")

        with self.assertRaises(ValidationError):
            duplicate.full_clean()

    @parameterized.expand(
        [
            ("пупу", "пупу"),
            ("БАРА", "БАра"),
            ("Бeрe", "Бере"),
        ],
    )
    def test_the_same_category_and_tag_names(self, category_name, tag_name):

        Category.objects.create(name=category_name, slug="categoryyy")
        tag = Tag(name=tag_name, slug="taggg")
        tag.full_clean()
