import unittest
from textnode import *
from ozutil import *

class TestTextNode(unittest.TestCase):
  def test_eq(self):
    node = TextNode("This is a text node", TextType.BOLD)
    node2 = TextNode("This is a text node", TextType.BOLD)
    self.assertEqual(node, node2)

  def test_eq_2(self):
    node1 = TextNode("This is a link node", TextType.LINK, "https://google.ca/")
    node2 = TextNode("This is a link node", TextType.LINK, "https://google.ca/")
    self.assertEqual(node1, node2)

  def test_neq(self):
    node1 = TextNode("This is a link node", TextType.LINK, "https://google.ca/")
    node2 = TextNode("This is an italic node", TextType.ITALIC, "https://google.ca")
    self.assertNotEqual(node1, node2)

  def test_neq_2(self):
    node1 = TextNode("This is a link node", TextType.LINK, "https://google.ca/")
    node2 = TextNode("This is a link node", TextType.LINK, None)
    self.assertNotEqual(node1, node2)

  def test_eq_3(self):
    node1 = TextNode("This is a link node", TextType.LINK, None)
    node2 = TextNode("This is a link node", TextType.LINK, None)
    self.assertEqual(node1, node2)

  def test_text_to_html_text(self):
    node = TextNode("This is a text node", TextType.TEXT)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, None)
    self.assertEqual(html_node.value, "This is a text node")

  def test_text_to_html_bold(self):
    node = TextNode("This is a bold node", TextType.BOLD)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "b")
    self.assertEqual(html_node.value, "This is a bold node")

  def test_text_to_html_italic(self):
    node = TextNode("This is an italic node", TextType.ITALIC)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "i")
    self.assertEqual(html_node.value, "This is an italic node")

  def test_text_to_html_code(self):
    node = TextNode("This is a code node", TextType.CODE)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "code")
    self.assertEqual(html_node.value, "This is a code node")

  def test_text_to_html_link(self):
    node = TextNode("This is a link node", TextType.LINK, "https://www.google.com/")
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "a")
    self.assertEqual(html_node.value, "This is a link node")
    self.assertEqual(html_node.props_to_html(), " href=\"https://www.google.com/\"")

  def test_text_to_html_image(self):
    node = TextNode("This is an image node", TextType.IMAGE, "https://www.google.com/")
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, "img")
    self.assertEqual(html_node.value, None)
    self.assertEqual(html_node.props_to_html(), " src=\"https://www.google.com/\" alt=\"This is an image node\"")


if __name__ == "__main__":
  unittest.main()