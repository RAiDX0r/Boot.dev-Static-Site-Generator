import unittest
# Import your specific function from your module file
from gencontent import extract_title

class TestExtractTitle(unittest.TestCase):

  # --- 1. HAPPY PATH (HD) SCENARIO ---
  
  def test_hd_single_line(self):
    """Test that a single valid H1 header is correctly returned as a string."""
    markdown = "# Hello World"
    expected = "Hello World"
    self.assertEqual(extract_title(markdown), expected)

  def test_hd_with_other_content(self):
    """Test that a single H1 header is found amidst other markdown text."""
    markdown = "Some introduction text.\n# My Official Title\nSome body paragraphs."
    expected = "My Official Title"
    self.assertEqual(extract_title(markdown), expected)

  # --- 2. MULTIPLE MATCHES SCENARIO (Exception expected) ---

  def test_multiple_h1_tags_raises_exception(self):
    """Test that finding more than one H1 tag raises an Exception."""
    markdown = "# First Title\n# Second Title"
    
    # self.assertRaises checks that an Exception is thrown by the black box
    with self.assertRaises(Exception) as context:
      extract_title(markdown)
    
    # Verifies the error message starts correctly
    self.assertTrue("Expected One H1 Tag" in str(context.exception))

  # --- 3. ZERO MATCHES SCENARIOS (Exception expected) ---

  def test_no_h1_tags_raises_exception(self):
    """Test that a completely missing H1 tag raises an Exception."""
    markdown = "Just normal paragraphs and text."
    with self.assertRaises(Exception) as context:
      extract_title(markdown)
    self.assertEqual(str(context.exception), "No H1 Tags Found.")

  def test_neg_no_space(self):
    """Test that a hash without a space is ignored and causes an Exception."""
    markdown = "#NoSpaceHeader"
    with self.assertRaises(Exception):
      extract_title(markdown)

  def test_neg_indented(self):
    """Test that indented headers are ignored and cause an Exception."""
    markdown = "  # Indented Header"
    with self.assertRaises(Exception):
      extract_title(markdown)

  # --- 4. EDGE & BOUNDARY SCENARIOS (Valid single matches) ---

  def test_edge_empty_content(self):
    """Test that a standalone '# ' returns an empty string successfully."""
    markdown = "# "
    expected = ""
    self.assertEqual(extract_title(markdown), expected)

  def test_edge_extra_spaces(self):
    """Test that extra spaces following the initial space are preserved."""
    markdown = "#   Title with spaces"
    expected = "  Title with spaces"
    self.assertEqual(extract_title(markdown), expected)
