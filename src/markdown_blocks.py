import re
from itertools import groupby
from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import text_node_to_html_node, TextNode, TextType
from inline_markdown import text_to_textnodes

REGEX_HEADING = r"^#{1,6} "
REGEX_CODE = r"^```\n([\s\S]*?\n)```$"
REGEX_QUOTE = r"^>"
REGEX_ORDERED_LIST = r"^[0-9]+\. "
REGEX_UNORDERED_LIST = r"^- "

class BlockType(Enum):
  PARAGRAPH = "paragraph"
  HEADING = "heading"
  CODE = "code"
  QUOTE = "quote"
  UNORDERED_LIST = "unordered_list"
  ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown:str) -> list[str]:
  RC = markdown.split("\n\n")

  RC = list(filter(None, RC))

  for index, value in enumerate(RC):
    RC[index] = value.strip()

  return RC

def block_to_block_type(text):
  RC: BlockType = None
  number_of_lines = text.count("\n") + 1
  
  if re.search(REGEX_HEADING, text) != None:
    RC = BlockType.HEADING
  elif re.search(REGEX_CODE, text) != None:
    RC = BlockType.CODE
  elif len(re.findall(REGEX_QUOTE, text, re.MULTILINE)) == number_of_lines:
    RC = BlockType.QUOTE
  elif len(re.findall(REGEX_UNORDERED_LIST, text, re.MULTILINE)) == number_of_lines:
    RC = BlockType.UNORDERED_LIST
  elif len(re.findall(REGEX_ORDERED_LIST, text, re.MULTILINE)) == number_of_lines:
    RC = BlockType.ORDERED_LIST
  else:
    RC = BlockType.PARAGRAPH
  
  return RC

def text_to_children(text: str) -> list[HTMLNode]:
  RC: list[LeafNode] = []

  # Convert newlines to spaces before processing
  for node in text_to_textnodes(text):
    RC.append(text_node_to_html_node(node))

  return RC

def process_text_to_list_item_children(text: str) -> list[HTMLNode]:
  RC: list[HTMLNode] = []
  
  for line in text.splitlines():
    RC.append(ParentNode("li", text_to_children(line)))
  
  return RC

def markdown_to_html_node(markdown) -> ParentNode:
  RC = ParentNode("div", [])
  markdown_blocks = markdown_to_blocks(markdown)

  for block in markdown_blocks:
    blocktype = block_to_block_type(block)

    if blocktype == BlockType.PARAGRAPH:
      RC.children.append(ParentNode("p", text_to_children(block.replace("\n", " "))))

    elif blocktype == BlockType.CODE:
      code_text = re.findall(REGEX_CODE, block, re.MULTILINE)
      code_text_node = TextNode(code_text[0], TextType.TEXT)
      code_html_node = text_node_to_html_node(code_text_node)
      code_node = ParentNode("code", [code_html_node])
      pre_node = ParentNode("pre", [code_node])
      RC.children.append(pre_node)
      
    elif blocktype == BlockType.HEADING:
      level = [(label, sum(1 for _ in group)) for label, group in groupby(block)][0][1]
      block = re.sub(REGEX_HEADING, "", block)
      RC.children.append(ParentNode(f"h{level}", text_to_children(block)))
      
    elif blocktype == BlockType.QUOTE:
      # strip ">" at the beginning of each line and strip leading & trailing whitespace
      block = re.sub(r"\s+", " ", block[1:].replace("\n>", " ")).strip()
      RC.children.append(ParentNode("blockquote", text_to_children(block)))

    elif blocktype == BlockType.ORDERED_LIST:
      block = re.sub(REGEX_ORDERED_LIST, "", block, flags=re.MULTILINE)
      ordered_list = ParentNode("ol", process_text_to_list_item_children(block))
      RC.children.append(ordered_list)

    elif blocktype == BlockType.UNORDERED_LIST:
      block = re.sub(REGEX_UNORDERED_LIST, "", block, flags=re.MULTILINE)
      unordered_list = ParentNode("ul", process_text_to_list_item_children(block))
      RC.children.append(unordered_list)

    else:
      raise Exception(f"Unknown Block Type: {blocktype}")
  
  return RC

