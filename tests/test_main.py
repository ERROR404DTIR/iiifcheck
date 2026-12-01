import unittest
from main import validate

class IIIFTests(unittest.TestCase):
    def test_v3_manifest(self):
        doc={"@context":"http://iiif.io/api/presentation/3/context.json","id":"m","type":"Manifest","items":[{"id":"c","type":"Canvas","width":10,"height":20,"items":[]}]}
        self.assertTrue(validate(doc)["valid"])
    def test_bad_dimensions(self):
        doc={"id":"m","type":"Manifest","items":[{"id":"c","type":"Canvas","width":0,"height":20}]}
        self.assertFalse(validate(doc)["valid"])
    def test_v2_manifest(self):
        doc={"@id":"m","@type":"sc:Manifest","sequences":[{"canvases":[{"@id":"c","@type":"sc:Canvas","width":10,"height":20}]}]}
        self.assertTrue(validate(doc)["valid"])
if __name__=="__main__": unittest.main()
