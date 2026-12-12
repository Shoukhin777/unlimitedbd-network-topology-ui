# Created and owned by Shoukhin.
import unittest,json,copy
from pathlib import Path
from core import render
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_nodes(self):self.assertEqual(render(E).count('class="node"'),3)
    def test_edges(self):self.assertEqual(render(E).count("<line "),2)
    def test_escape(self):
        d=copy.deepcopy(E);d["nodes"][0]["label"]="<script>bad</script>";self.assertIn("&lt;script&gt;bad",render(d));self.assertNotIn("<script>bad",render(d))
    def test_deterministic(self):self.assertEqual(render(E),render(dict(nodes=E["nodes"][::-1],links=E["links"][::-1])))
    def test_missing(self):
        with self.assertRaises(ValueError):render(dict(E,links=[dict(a="a",b="unknown")]))
    def test_duplicate(self):
        with self.assertRaises(ValueError):render(dict(E,nodes=E["nodes"]*2))
    def test_self_link(self):
        with self.assertRaises(ValueError):render(dict(E,links=[dict(a="a",b="a")]))
    def test_filter(self):self.assertIn('addEventListener("input"',render(E))
