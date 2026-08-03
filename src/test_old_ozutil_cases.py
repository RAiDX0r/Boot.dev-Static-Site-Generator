import unittest
from textnode import *
from markdown_blocks import *
from inline_markdown import *

class TestOzTest(unittest.TestCase):
  def test_split_code(self):
    test_answers = [TextNode("This is text with a ", TextType.TEXT),TextNode("code block", TextType.CODE),TextNode(" word", TextType.TEXT)]
    node = TextNode("This is text with a `code block` word", TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)   
    test_answer_string = " | ".join(map(lambda x: repr(x), test_answers))
    answer_string = " | ".join(map(lambda x: repr(x), new_nodes))
    self.assertEqual(answer_string, test_answer_string)

  def test_split_bold(self):
    test_answers = [TextNode("This is text with a ", TextType.TEXT),TextNode("bold block", TextType.BOLD),TextNode(" word", TextType.TEXT)]
    node = TextNode("This is text with a **bold block** word", TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)   
    test_answer_string = " | ".join(map(lambda x: repr(x), test_answers))
    answer_string = " | ".join(map(lambda x: repr(x), new_nodes))
    self.assertEqual(answer_string, test_answer_string)

  def test_split_italic(self):
    test_answers = [TextNode("This is text with a ", TextType.TEXT),TextNode("italic block", TextType.ITALIC),TextNode(" word", TextType.TEXT)]
    node = TextNode("This is text with a _italic block_ word", TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)   
    test_answer_string = " | ".join(map(lambda x: repr(x), test_answers))
    answer_string = " | ".join(map(lambda x: repr(x), new_nodes))
    self.assertEqual(answer_string, test_answer_string)

  def test_split_delimiter_not_found_unbalanced_amount(self):
    node = TextNode("This is text with a _italic block word", TextType.TEXT)
    with self.assertRaises(DelimiterNotFound):
      split_nodes_delimiter([node], "_", TextType.ITALIC)

  def test_extract_markdown_images(self):
    matches = extract_markdown_images("This is text with an ![image](https://imgur.com)")
    self.assertListEqual([("image", "https://imgur.com")], matches)

  def test_extract_markdown_images_02(self):
    matches = extract_markdown_images("This is text with an ![image](https://imgur.com)")
    self.assertListEqual([("image", "https://imgur.com")], matches)

  def test_extract_markdown_links(self):
    matches = extract_markdown_links("This is text with a [link](https://google.com)")
    self.assertListEqual([("link", "https://google.com")], matches)

  def test_extract_markdown_links_02(self):
    matches = extract_markdown_links("This is text with a [lin(6)k](https://google.com)")
    self.assertListEqual([("lin(6)k", "https://google.com")], matches)

  def test_split_images_01(self):
    node = TextNode(
      "This is text with an ![image](https://imgur.com) and another ![second image](https://imgur.com)",
      TextType.TEXT,
    )
    new_nodes = split_nodes_image([node])
    self.assertListEqual(
      [
        TextNode("This is text with an ", TextType.TEXT),
        TextNode("image", TextType.IMAGE, "https://imgur.com"),
        TextNode(" and another ", TextType.TEXT),
        TextNode("second image", TextType.IMAGE, "https://imgur.com"),
      ],
      new_nodes,
    )

  def test_split_links_01(self):
    node = TextNode(
      "This is text with an [link](https://imgur.com) and another [second link](https://imgur.com)",
      TextType.TEXT,
    )
    new_nodes = split_nodes_link([node])
    self.assertListEqual(
      [
        TextNode("This is text with an ", TextType.TEXT),
        TextNode("link", TextType.LINK, "https://imgur.com"),
        TextNode(" and another ", TextType.TEXT),
        TextNode("second link", TextType.LINK, "https://imgur.com"),
      ],
      new_nodes,
    )

  def test_split_links_02(self):
    node = TextNode("[link](https://imgur.com)", TextType.TEXT)
    new_nodes = split_nodes_link([node])
    self.assertListEqual([TextNode("link", TextType.LINK, "https://imgur.com")], new_nodes)
  def test_split_images_02(self):
    node = TextNode("![image](https://imgur.com)![second image](https://imgur.com)", TextType.TEXT)
    new_nodes = split_nodes_image([node])
    self.assertListEqual([TextNode("image", TextType.IMAGE, "https://imgur.com"), TextNode("second image", TextType.IMAGE, "https://imgur.com")], new_nodes)

  def test_text_to_text_nodes_01(self):
    text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://imgur.com) and a [link](https://boot.dev)"
    node_output = [
      TextNode("This is ", TextType.TEXT),
      TextNode("text", TextType.BOLD),
      TextNode(" with an ", TextType.TEXT),
      TextNode("italic", TextType.ITALIC),
      TextNode(" word and a ", TextType.TEXT),
      TextNode("code block", TextType.CODE),
      TextNode(" and an ", TextType.TEXT),
      TextNode("obi wan image", TextType.IMAGE, "https://imgur.com"),
      TextNode(" and a ", TextType.TEXT),
      TextNode("link", TextType.LINK, "https://boot.dev"),
    ]
    self.assertListEqual(node_output, text_to_textnodes(text))
   
  def test_text_to_text_nodes_02(self):
    text = "This text has no markdown."
    node_output= [TextNode("This text has no markdown.", TextType.TEXT)]
    self.assertListEqual(node_output, text_to_textnodes(text))

  def test_text_to_text_nodes_03(self):
    text = "**This text is entirely markdown.**"
    node_output= [TextNode("This text is entirely markdown.", TextType.BOLD)]
    self.assertListEqual(node_output, text_to_textnodes(text))

  def test_text_to_text_nodes_04(self):
    text = "**This text**_ has_ multiple markdowns."
    node_output= [TextNode("This text", TextType.BOLD),
                  TextNode(" has", TextType.ITALIC),
                  TextNode(" multiple markdowns.", TextType.TEXT)]
    self.assertListEqual(node_output, text_to_textnodes(text))

  def test_text_to_text_nodes_05(self):
    text = "**This text**** has** multiple markdowns."
    node_output= [TextNode("This text", TextType.BOLD),
                  TextNode(" has", TextType.BOLD),
                  TextNode(" multiple markdowns.", TextType.TEXT)]
    self.assertListEqual(node_output, text_to_textnodes(text))

  def test_text_to_text_nodes_06(self):
    text = "![First Alt Text](Image URL)![Second Alt Text](Image URL)[First Alt Text](Link URL)![Third Alt Text](Image URL)[Second Alt Text](Link URL)[Third Alt Text](Link URL)"
    node_output= [
      TextNode("First Alt Text", TextType.IMAGE, "Image URL"),
      TextNode("Second Alt Text", TextType.IMAGE, "Image URL"),
      TextNode("First Alt Text", TextType.LINK, "Link URL"),
      TextNode("Third Alt Text", TextType.IMAGE, "Image URL"),
      TextNode("Second Alt Text", TextType.LINK, "Link URL"),
      TextNode("Third Alt Text", TextType.LINK, "Link URL"),
    ]
    self.assertListEqual(node_output, text_to_textnodes(text))

  def test_markdown_to_blocks(self):
    md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
    blocks = markdown_to_blocks(md)
    self.assertEqual(
      blocks,
      [
        "This is **bolded** paragraph",
        "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
        "- This is a list\n- with items",
      ],
    )

  # --- Heading Block Types ---

  def test_block_types_heading_1(self):
    self.assertEqual(BlockType.HEADING, block_to_block_type("# Heading 1"))

  def test_block_types_heading_2(self):
    self.assertEqual(BlockType.HEADING, block_to_block_type("## Heading 2"))

  def test_block_types_heading_3(self):
    self.assertEqual(BlockType.HEADING, block_to_block_type("### Heading 3"))

  def test_block_types_heading_4(self):
    self.assertEqual(BlockType.HEADING, block_to_block_type("#### Heading 4"))

  def test_block_types_heading_5(self):
    self.assertEqual(BlockType.HEADING, block_to_block_type("##### Heading 5"))

  def test_block_types_heading_6(self):
    self.assertEqual(BlockType.HEADING, block_to_block_type("###### Heading 6"))

  def test_block_types_heading_7_becomes_paragraph(self):
    self.assertEqual(BlockType.PARAGRAPH, block_to_block_type("####### Heading 7"))

  # --- Code Block Types ---

  def test_block_types_code_positive_01(self):
    case = "```\ncode block\n```"
    self.assertEqual(BlockType.CODE, block_to_block_type(case))

  def test_block_types_code_negative_inline(self):
    self.assertNotEqual(BlockType.CODE, block_to_block_type("```code block```"))

  def test_block_types_code_negative_missing_trailing_newline(self):
    case = "```code block\n```"
    self.assertNotEqual(BlockType.CODE, block_to_block_type(case))

  def test_block_types_code_negative_missing_leading_newline(self):
    case = "```\ncode block```"
    self.assertNotEqual(BlockType.CODE, block_to_block_type(case))

  # --- Quote Block Types ---

  def test_block_types_quote_positive(self):
    case = ">Test\n> Test\n>   Test"
    self.assertEqual(BlockType.QUOTE, block_to_block_type(case))

  def test_block_types_quote_negative(self):
    case = "\n>Test\n Test\n>   Test"
    self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(case))

  # --- Unordered List Block Types ---

  def test_block_types_unordered_list_positive(self):
    case = "- Test\n- Test\n-   Test"
    self.assertEqual(BlockType.UNORDERED_LIST, block_to_block_type(case))

  def test_block_types_unordered_list_negative(self):
    case = "\n-Test\n Test\n-   Test"
    self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(case))

  # --- Ordered List Block Types ---

  def test_block_types_ordered_list_positive_01(self):
    case = "1. Test\n2. Test\n3.   Test"
    self.assertEqual(BlockType.ORDERED_LIST, block_to_block_type(case))

  def test_block_types_ordered_list_positive_02(self):
    case = "1. Test\n2. Test\n300.   Test"
    self.assertEqual(BlockType.ORDERED_LIST, block_to_block_type(case))

  def test_block_types_ordered_list_positive_03(self):
    case = "111. Test\n02. Test\n130.   Test"
    self.assertEqual(BlockType.ORDERED_LIST, block_to_block_type(case))

  def test_block_types_ordered_list_negative_01(self):
    case = "\n1.Test\n2 Test\n3.   Test"
    self.assertNotEqual(BlockType.ORDERED_LIST, block_to_block_type(case))

  def test_block_types_ordered_list_negative_02(self):
    case = "1.Test\n2 Test\n3.   Test\n"
    self.assertNotEqual(BlockType.ORDERED_LIST, block_to_block_type(case))

  # --- Markdown HTML Conversions ---

  def test_paragraphs(self):
    md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
    node = markdown_to_html_node(md)
    html = node.to_html()
    self.assertEqual(
      html,
      "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
    )

  def test_codeblock(self):
      md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

      node = markdown_to_html_node(md)
      html = node.to_html()
      self.assertEqual(
          html,
          "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
      )

