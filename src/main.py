import os, shutil, gencontent, sys

def main():
  basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
  wipe_and_populate_directory("./static/", "./docs/")
  gencontent.generate_pages_recursive("content/", "template.html", "docs/", basepath)

def wipe_and_populate_directory(source_directory, target_directory, _first_run: bool = True):
  if os.path.exists(source_directory) == False:
    raise Exception("Source Directory Does Not Exist: " + source_directory)
  else:
    if _first_run == True and os.path.exists(target_directory) == True:
      print(f"First Run True: Deleting And Recreating [{target_directory}]")
      shutil.rmtree(target_directory)
    else:
      print(f"In [{target_directory}]")

    # Create the target directory if it doesn't exist and continue along if it does
    os.makedirs(target_directory, exist_ok=True)
    directory_listing = os.listdir(source_directory)

    for entry in directory_listing:
      if os.path.isfile(os.path.join(source_directory, entry)) == True:
        print(f" >>> Adding File: {entry}")
        shutil.copy(os.path.join(source_directory, entry), os.path.join(target_directory, entry))
      elif os.path.isdir(os.path.join(source_directory, entry)) == True:
        print(f" >>> Adding Directory: {entry}")
        # The recursive call will create the directory via os.makedirs()
        wipe_and_populate_directory(os.path.join(source_directory, entry), os.path.join(target_directory, entry), False)
      else:
        raise Exception(f"Unknown Entry: {os.path.join(source_directory, entry)}")
  
main()
