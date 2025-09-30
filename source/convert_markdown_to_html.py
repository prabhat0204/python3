import os
import logging

class MarkdownToHTMLConverter:
    MAX_LINE_LENGTH = 1000

    def __init__(self, input_file, output_file, debug_mode=False):
        self.input_file = input_file
        self.output_file = output_file
        self.debug_mode = debug_mode
        self.metadata = ""
        self.toc = []
        self.body_content = []
        self.current_list_type = None
        self.current_list_items = []

    def convert(self):
        logging.info("Conversion started.")
        try:
            self._prepare_output_file()
            self._process_input_file()
            self._write_output_file()
        except FileNotFoundError:
            logging.error("Input file not found.")
            raise
        except Exception as e:
            logging.error(f"Error during conversion: {e}")
            raise
        finally:
            if not self.debug_mode:
                self._cleanup()
        logging.info("Conversion completed.")

    def _prepare_output_file(self):
        if os.path.exists(self.output_file):
            os.remove(self.output_file)

    def _process_input_file(self):
        if not os.path.exists(self.input_file):
            raise FileNotFoundError("Input file does not exist.")
        with open(self.input_file, 'r') as file:
            for line in file:
                if len(line) > self.MAX_LINE_LENGTH:
                    logging.warning("Line exceeds maximum length and will be truncated.")
                    line = line[:self.MAX_LINE_LENGTH]
                self._categorize_line(line.strip())

        if self.current_list_type:
            self._finalize_list()

    def _categorize_line(self, line):
        if not line:
            return
        if line.startswith("---") and not self.metadata:
            self.metadata = line.strip("---").strip()
        elif line.startswith("#"):
            self._process_header(line)
        elif line.startswith("- "):
            self._process_list_item(line, "ul")
        elif line[0].isdigit() and line[1] == ".":
            self._process_list_item(line, "ol")
        else:
            self._process_plain_text(line)

    def _process_header(self, line):
        self._finalize_list()
        level = len(line) - len(line.lstrip("#"))
        header_text = line.lstrip("#").strip()
        tag_id = header_text.lower().replace(" ", "-")
        self.toc.append((level, header_text, tag_id))
        self.body_content.append(f"<h{level} id='{tag_id}'>{header_text}</h{level}>")

    def _process_list_item(self, line, list_type):
        if self.current_list_type and self.current_list_type != list_type:
            self._finalize_list()
        self.current_list_type = list_type
        self.current_list_items.append(line[2:].strip())

    def _process_plain_text(self, line):
        self._finalize_list()
        self.body_content.append(f"<p>{line}</p>")

    def _finalize_list(self):
        if self.current_list_type:
            list_tag = "ul" if self.current_list_type == "ul" else "ol"
            self.body_content.append(f"<{list_tag}>")
            for item in self.current_list_items:
                self.body_content.append(f"<li>{item}</li>")
            self.body_content.append(f"</{list_tag}>")
            self.current_list_type = None
            self.current_list_items = []

    def _write_output_file(self):
        with open(self.output_file, 'w') as file:
            file.write("<!DOCTYPE html>\n<html>\n<head>\n")
            file.write(f"<title>{self.metadata}</title>\n</head>\n<body>\n")
            file.write("<nav><ul>\n")
            for level, text, tag_id in self.toc:
                file.write(f"<li><a href='#{tag_id}'>{text}</a></li>\n")
            file.write("</ul></nav>\n")
            file.write("\n".join(self.body_content))
            file.write("\n</body>\n</html>")

    def _cleanup(self):
        try:
            if os.path.exists(self.output_file):
                os.remove(self.output_file)
        except Exception as e:
            logging.error(f"Error during cleanup: {e}")