import re
from textnode import TextNode, TextType

REGEX_IMAGES = r"!\[(.*?)\]\((.*?)\)"
REGEX_LINKS = r"(?<!!)\[(.*?)\]\((.*?)\)"

class DelimiterNotFound(Exception):
  pass

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
  RC: list[TextNode] = []

  for node in old_nodes:
    if node.text_type != TextType.TEXT or delimiter not in node.text:
      RC.append(node)
    else:
      splits = node.text.split(delimiter)

      if len(splits) % 2 == 0:
        raise DelimiterNotFound
      else:
        for i, line in enumerate(splits):
          if line != "":
            if (i + 1) % 2 == 0:
              RC.append(TextNode(line, text_type))
            else:
              RC.append(TextNode(line, TextType.TEXT))

  return RC

def split_nodes_helper(nodes: list[TextNode], text_type: TextType) -> list[TextNode]:
  RC: list[TextNode] = []
  markup_matches = None
  delimiter = ""

  for node in nodes:
    if node.text_type != TextType.TEXT:
      RC.append(node)
    else:
      node_text = node.text
      match text_type:
        case TextType.LINK:
          markup_matches = extract_markdown_links(node_text)
        case TextType.IMAGE:
          markup_matches = extract_markdown_images(node_text)
        case _:
          raise Exception(f"Invalid Value For text_type [{text_type}]!  Image Or Link Expected.")

      if len(markup_matches) == 0:
        RC.append(node)
      else:
        for match in markup_matches:
          delimiter = f"[{match[0]}]({match[1]})" if text_type == TextType.LINK else f"![{match[0]}]({match[1]})"
          before_text, node_text = node_text.split(delimiter, 1)

          if before_text != "":
            RC.append(TextNode(before_text, TextType.TEXT))

          RC.append(TextNode(match[0], text_type, match[1]))

        if node_text != "":
          RC.append(TextNode(node_text, TextType.TEXT))
  return RC

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
  return split_nodes_helper(old_nodes, TextType.IMAGE)

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
  return split_nodes_helper(old_nodes, TextType.LINK)

def extract_markdown_images(text) -> list[tuple[str, str]]:
  return re.findall(REGEX_IMAGES, text)

def extract_markdown_links(text) -> list[tuple[str, str]]:
 return re.findall(REGEX_LINKS, text)

def text_to_textnodes(text) -> list[TextNode]:
  original_node = TextNode(text, TextType.TEXT)
  RC = [original_node]

  RC = split_nodes_delimiter(RC, "`", TextType.CODE)
  RC = split_nodes_delimiter(RC, "**", TextType.BOLD)
  RC = split_nodes_delimiter(RC, "_", TextType.ITALIC)
  RC = split_nodes_image(RC)
  RC = split_nodes_link(RC)

  return RC
