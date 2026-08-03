import unittest
from htmlnode import *

class TestHtmlNode(unittest.TestCase):
  children: list[HTMLNode] = [10]
  props: dict[str, str] = {"href": "https://www.google.com", "target": "_blank"}

  def test_eq(self):
    node1 = repr(HTMLNode())
    node2 = repr(HTMLNode())
    self.assertEqual(node1, node2)

  def test_eq_2(self):
    node1 = repr(HTMLNode("head", " /", self.children, self.props))
    node2 = repr(HTMLNode("head", " /", self.children, self.props))
    self.assertEqual(node1, node2)

  def test_eq_3(self):
    node1 = repr(HTMLNode("p", "style", [HTMLNode(), HTMLNode("None"), {"style": "css"}]))
    node2 = repr(HTMLNode("p", "style", [HTMLNode(), HTMLNode("None"), {"style": "css"}]))
    self.assertEqual(node1, node2)

  def test_eq_4(self):
    node = HTMLNode(None, None, None, self.props).props_to_html()
    self.assertEqual(" href=\"https://www.google.com\" target=\"_blank\"", node)

  def test_neq(self):
    node1 = repr(HTMLNode("This is a link node", "https://google.ca/", None))
    node2 = repr(HTMLNode("This is an italic node", "https://google.ca/", None))
    self.assertNotEqual(node1, node2)

  def test_neq_2(self):
    node1 = repr(HTMLNode("This is a link node", None, self.children))
    node2 = repr(HTMLNode("This is a link node", None, None, self.props))
    self.assertNotEqual(node1, node2)

if __name__ == "__main__":
  unittest.main()