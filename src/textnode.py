from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
  TEXT = "text"
  BOLD = "bold"
  ITALIC = "italic"
  CODE = "code"
  LINK = "link"
  IMAGE = "image"

class TextNode:
  def __init__(self, text: str, text_type: TextType, url:str | None = None):
    self.text: str = text
    self.text_type: TextType = text_type
    self.url: str | None = url

  # Iterate though class variables and return true is self variables are equal to other variables
  def __eq__(self, other):
    RC = False
    i: int = 0
    members = list(vars(self).items())

    if type(other) is TextNode:
      RC = True

      while i < len(members) and RC == True:
        key, value = members[i]

        # Filter out magic methods/attributes and callable functions
        if not key.startswith("__") and not callable(value):
          if self[key] != other[key]:
            RC = False
        
        i += 1
      
    return RC  

  def __getitem__(self, key):
    return getattr(self, key)

  def __repr__(self):
    text = self.text if self.text != None else ""
    return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
  RC = None

  match text_node.text_type:
    case TextType.TEXT:
      RC = LeafNode(None, text_node.text)
    case TextType.BOLD:
      RC = LeafNode("b", text_node.text)
    case TextType.ITALIC:
      RC = LeafNode("i", text_node.text)
    case TextType.CODE:
      RC = LeafNode("code", text_node.text)
    case TextType.LINK:
      RC = LeafNode("a", text_node.text, {"href": text_node.url})
    case TextType.IMAGE:
      RC = LeafNode("img", None, {"src":text_node.url, "alt": text_node.text})

  return RC
