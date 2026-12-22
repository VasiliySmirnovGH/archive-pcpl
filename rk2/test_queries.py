import unittest

from rk1.models import Part, Supplier, Supply
from rk1.queries import query_g1, query_g2, query_g3


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.suppliers = [
            Supplier(7, "Бор"), Supplier(5, "Алмаз"), Supplier(9, "Астра")
        ]
        self.parts = [
            Part(12, "Опора", 100, 5), Part(15, "Ролик", 80, 7),
            Part(25, "Ось", 10, 5)
        ]

    def test_g1_keeps_empty_supplier_and_filters_by_first_letter(self):
        self.assertEqual(query_g1(self.suppliers, self.parts), {
            "Алмаз": ["Опора", "Ось"], "Астра": []
        })

    def test_g2_uses_maximum_and_skips_empty_group(self):
        result = query_g2(self.suppliers, self.parts)
        self.assertEqual(result, [("Алмаз", 100), ("Бор", 80)])

    def test_g3_uses_links_and_sorts_by_supplier(self):
        links = [Supply(7, 12), Supply(9, 15), Supply(5, 12)]
        result = query_g3(self.suppliers, self.parts, links)
        self.assertEqual(result, [
            ("Опора", "Алмаз"), ("Ролик", "Астра"), ("Опора", "Бор")
        ])


if __name__ == "__main__":
    unittest.main()
