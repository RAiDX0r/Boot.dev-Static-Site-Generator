import re, os, markdown_blocks, pathlib


def extract_title(markdown) -> str:
  RC: str = ""
  matches = re.findall(r"^# (.*)", markdown, flags=re.MULTILINE)

  if len(matches) == 0:
    raise Exception("No H1 Tags Found.")
  elif len(matches) > 1:
    raise Exception("Expected One H1 Tag.  Found " + str(len(matches)))
  else:
    RC = matches[0]

  return RC

def generate_page(from_path, template_path, dest_path, basepath):
  destination_directory = os.path.dirname(dest_path)
  with open(from_path) as file:
    from_file_string = file.read()
  with open(template_path) as file:
    template_file_string = file.read()
  from_html = markdown_blocks.markdown_to_html_node(from_file_string).to_html()
  from_title = extract_title(from_file_string)
  html_page = template_file_string.replace("{{ Title }}", from_title).replace("{{ Content }}", from_html)
  html_page = html_page.replace("href=\"/", str(f"href=\"{basepath}")).replace("src=\"/", str(f"src=\"{basepath}"))
  
  print(f"Generating page from [{from_path}] to [{dest_path}] using [{template_path}]")
  os.makedirs(destination_directory, exist_ok=True)
  with open(dest_path, "w") as file:
    file.write(html_page)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
  content_directory = pathlib.Path(dir_path_content)
  content_directory_listing = os.listdir(content_directory)
  destination_directory_path = pathlib.Path(dest_dir_path)

  for entry in content_directory_listing:
    entry_path = content_directory / entry

    if os.path.isfile(entry_path) == True and entry.endswith(".md"):
      destination_directory_full_file_path = (destination_directory_path / entry).with_suffix(".html")
      generate_page(entry_path, template_path, destination_directory_full_file_path, basepath)
        
    else:
      new_destination_path = destination_directory_path / entry
      os.makedirs(new_destination_path, 0o755, exist_ok=True)
      generate_pages_recursive(os.path.join(content_directory, entry), template_path, new_destination_path, basepath)
      