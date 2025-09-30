package utils

import re

def read_file_line_by_line(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.readlines()
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {file_path}")
    except IOError:
        raise IOError(f"Error reading file: {file_path}")

def parse_comments(lines):
    block_comment_pattern = re.compile(r'/\*.*?\*/', re.DOTALL)
    single_line_comment_pattern = re.compile(r'//.*')
    keyword_pattern = re.compile(r'@(main|def|stat|note)')
    
    parsed_comments = []
    intermediate_dataset = set()
    
    for line in lines:
        block_comments = block_comment_pattern.findall(line)
        single_line_comments = single_line_comment_pattern.findall(line)
        
        for comment in block_comments + single_line_comments:
            keywords = keyword_pattern.findall(comment)
            comment_data = {
                'comment': comment.strip(),
                'keywords': keywords
            }
            comment_key = (comment_data['comment'], tuple(comment_data['keywords']))
            if comment_key not in intermediate_dataset:
                intermediate_dataset.add(comment_key)
                parsed_comments.append(comment_data)
    return parsed_comments

def validate_optional_parameters(section_aliases, section_order, section_headers, sections_scrubbed):
    if section_aliases and not isinstance(section_aliases, dict):
        raise ValueError("section_aliases must be a dictionary")
    if section_order and not isinstance(section_order, list):
        raise ValueError("section_order must be a list")
    if section_headers and not isinstance(section_headers, list):
        raise ValueError("section_headers must be a list")
    if sections_scrubbed and not isinstance(sections_scrubbed, list):
        raise ValueError("sections_scrubbed must be a list")

def write_metadata_to_file(output_path, metadata, section_aliases=None, section_order=None, section_headers=None, sections_scrubbed=None):
    validate_optional_parameters(section_aliases, section_order, section_headers, sections_scrubbed)
    
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            if section_headers:
                for header in section_headers:
                    file.write(f"{header}\n")
            
            for section in section_order or metadata.keys():
                if sections_scrubbed and section in sections_scrubbed:
                    continue
                
                alias = section_aliases.get(section, section) if section_aliases else section
                file.write(f"Section: {alias}\n")
                
                for item in metadata.get(section, []):
                    comment = item.get('comment', '')
                    keywords = ', '.join(item.get('keywords', []))
                    if len(comment) > 500 or len(keywords) > 100:
                        continue
                    file.write(f"Comment: {comment}\nKeywords: {keywords}\n")
    except IOError:
        raise IOError(f"Error writing to file: {output_path}")