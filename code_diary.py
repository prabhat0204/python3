import os
import datetime
import logging

def initialize_logging():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def check_and_create_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

def check_file_exists(file_path):
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

def read_main_file(file_path):
    check_file_exists(file_path)
    with open(file_path, 'r') as file:
        return file.readlines()

def process_included_files(file_paths, processed_files):
    lines = []
    for file_path in file_paths:
        if file_path not in processed_files:
            check_file_exists(file_path)
            processed_files.add(file_path)
            with open(file_path, 'r') as file:
                lines.extend(file.readlines())
    return lines

def parse_comments(lines):
    return [line.strip() for line in lines if line.strip().startswith('#')]

def write_metadata(output_file, metadata):
    with open(output_file, 'w') as file:
        for key, value in metadata.items():
            file.write(f"{key}: {value}\n")

def write_output_file(output_file, lines):
    with open(output_file, 'a') as file:
        file.writelines(lines)

def create_scrubbed_version(output_file, scrubbed_file):
    with open(output_file, 'r') as file:
        lines = file.readlines()
    scrubbed_lines = [line for line in lines if not line.strip().startswith('#')]
    with open(scrubbed_file, 'w') as file:
        file.writelines(scrubbed_lines)

def handle_optional_parameters(lines, section_aliases, section_order, section_headers, sections_scrubbed):
    if section_aliases:
        lines = [line.replace(alias, section_aliases[alias]) for alias in section_aliases for line in lines]
    if section_order:
        lines = sorted(lines, key=lambda line: section_order.index(line.split()[0]) if line.split()[0] in section_order else len(section_order))
    if section_headers:
        lines = [f"{section_headers.get(line.split()[0], '')}\n{line}" if line.split()[0] in section_headers else line for line in lines]
    if sections_scrubbed:
        lines = [line for line in lines if line.split()[0] not in sections_scrubbed]
    return lines

def main():
    initialize_logging()
    logging.info("Script execution started.")

    main_file_path = 'main.sas'
    output_directory = 'output'
    output_file = os.path.join(output_directory, 'output.txt')
    scrubbed_file = os.path.join(output_directory, 'scrubbed_output.txt')
    debug_mode = True

    section_aliases = {'%include': 'INCLUDE'}
    section_order = ['INCLUDE', 'DATA', 'PROC']
    section_headers = {'INCLUDE': 'Included Files:', 'DATA': 'Data Section:', 'PROC': 'Procedure Section:'}
    sections_scrubbed = ['DEBUG']

    check_and_create_directory(output_directory)

    metadata = {
        'Title': 'Code Diary',
        'Version': '1.0',
        'Authors': 'Team',
        'Organization': 'Organization Name',
        'Date': str(datetime.date.today())
    }

    write_metadata(output_file, metadata)

    main_file_lines = read_main_file(main_file_path)
    included_files = [line.strip().split()[1] for line in main_file_lines if line.strip().startswith('%include')]
    processed_files = set()

    all_lines = main_file_lines + process_included_files(included_files, processed_files)
    all_lines = handle_optional_parameters(all_lines, section_aliases, section_order, section_headers, sections_scrubbed)
    comments = parse_comments(all_lines)

    write_output_file(output_file, all_lines)

    if scrubbed_file:
        create_scrubbed_version(output_file, scrubbed_file)

    if not debug_mode:
        processed_files.clear()

    logging.info("Script execution completed.")

if __name__ == "__main__":
    main()