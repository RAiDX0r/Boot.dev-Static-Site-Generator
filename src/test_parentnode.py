import unittest
from htmlnode import ParentNode, LeafNode

class TestLeafNode(unittest.TestCase):
  props: dict[str, str] = {"href": "https://www.google.com", "target": "_blank"}

  def test_to_html_with_children(self):
    child_node = LeafNode("span", "child")
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

  def test_to_html_with_grandchildren(self):
    grandchild_node = LeafNode("b", "grandchild")
    child_node = ParentNode("span", [grandchild_node])
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(parent_node.to_html(),"<div><span><b>grandchild</b></span></div>")

  def test_01(self):
    with self.assertRaises(TypeError):
      node = ParentNode()

  def test_02(self):
    with self.assertRaises(ValueError):
      node = ParentNode("", "LINK").to_html()

  def test_03(self):
    with self.assertRaises(ValueError):
      node = ParentNode("head", "").to_html()


if __name__ == "__main__":
  unittest.main()