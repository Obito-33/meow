import unittest
from backend.app import parse_intent_response

class IntentParsingTests(unittest.TestCase):
    def test_valid_intent(self):
        result = parse_intent_response('{"intent":"come","confidence":0.91,"explanation":"Calling the cat."}')
        self.assertEqual(result["intent"], "come")
        self.assertEqual(result["confidence"], 0.91)
    def test_invalid_intent_becomes_unknown(self):
        result = parse_intent_response('{"intent":"angry","confidence":3}')
        self.assertEqual(result["intent"], "unknown")
        self.assertEqual(result["confidence"], 1.0)
    def test_invalid_json_rejected(self):
        with self.assertRaises(ValueError):
            parse_intent_response("not json")

    def test_non_object_json_rejected(self):
        for content in ("null", "[]", "123", "\"text\""):
            with self.subTest(content=content):
                with self.assertRaises(ValueError):
                    parse_intent_response(content)

if __name__ == "__main__":
    unittest.main()
