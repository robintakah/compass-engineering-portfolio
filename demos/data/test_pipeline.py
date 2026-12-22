import unittest
from data.pipeline import ingest

class PipelineTest(unittest.TestCase):
    def test_normalise_and_provenance(self):
        a={"id":"F-01","name":" Guide ","category":"BOOK"}
        b={"id":"F-01","name":"Guide","category":"book"}
        self.assertEqual(ingest([a]),ingest([b]))
        self.assertEqual(len(ingest([a])[0]["content_sha256"]),64)
    def test_duplicate(self):
        row={"id":"F-01","name":"Guide","category":"book"}
        with self.assertRaises(ValueError): ingest([row,row])
    def test_invalid_fields(self):
        with self.assertRaises(ValueError): ingest([{"id":"F-01","name":"Guide"}])
