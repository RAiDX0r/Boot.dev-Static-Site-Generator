class HTMLNode:
  def __init__(self, tag:str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict[str:str] | None = None):
    self.tag: str | None = tag
    self.value: str | None = value
    self.children: list[HTMLNode] | None = children
    self.props: dict[str:str] | None = props

  def __repr__(self):
    return f"TAG({self.tag}) || VALUE({self.value}) || CHILDREN({len(self.children) if self.children != None else "None"}) || PROPS({self.props})"

  def to_html(self):
    raise NotImplementedError
  
  def props_to_html(self) -> str | None:
    RC = None

    if self.props != None:
      RC = ""

      for key, value in self.props.items():
        RC += f" {key}=\"{value}\""

    return RC
  
class LeafNode(HTMLNode):
  def __init__(self, tag:str | None, value:str, props = None):
    super().__init__(tag, value, None, props)

  def __repr__(self):
    return f"TAG({self.tag}) || VALUE({self.value}) || PROPS({self.props})"

  def to_html(self):
    RC = None

    if self.tag != "img" and (self.value == None or self.value == ""):
      raise ValueError("All leaf nodes must have a value.")
    elif self.tag == None or self.tag == "":
      RC = self.value
    elif self.tag == "img":
      RC = f"<{self.tag}{self.props_to_html() if self.props != None else ""} />"
    else:
      RC = f"<{self.tag}{self.props_to_html() if self.props != None else ""}>{self.value}</{self.tag}>"

    return RC
  
class ParentNode(HTMLNode):
  def __init__(self, tag: str, children: list[HTMLNode], props: dict[str, str] = None):
    super().__init__(tag, None, children, props)

  def to_html(self):
    RC = None

    if self.tag == None or self.tag == "":
      raise ValueError("Parent nodes must have a tag.")
    elif self.children == None or self.children == "":
      raise ValueError("Parent nodes must have children.")
    else:
      RC = f"<{self.tag}{self.props_to_html() if self.props != None else ""}>"

      for i in range(len(self.children)):
        RC += self.children[i].to_html()

      RC += f"</{self.tag}>"

    return RC