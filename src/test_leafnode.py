import unittest
from htmlnode import LeafNode

class TestLeafNode(unittest.TestCase):
  props: dict[str, str] = {"href": "https://www.google.com", "target": "_blank"}

  def test_leaf_to_html_p(self):
    node = LeafNode("p", "Hello, world!")
    self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

  def test_01(self):
    with self.assertRaises(TypeError):
      node1 = LeafNode()

  def test_02(self):
    node = LeafNode("a", "LINK", self.props)
    self.assertEqual(node.to_html(), "<a href=\"https://www.google.com\" target=\"_blank\">LINK</a>")

  def test_03(self):
    with self.assertRaises(ValueError):
      node = LeafNode(None, "").to_html()

  def test_04(self):
    node = LeafNode(None, "OzTest")
    self.assertEqual(node.to_html(), "OzTest")

if __name__ == "__main__":
  unittest.main()