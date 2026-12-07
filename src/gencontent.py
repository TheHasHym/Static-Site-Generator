import os

from html_utils import markdown_to_html_node


def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
    if os.path.isdir(from_path):
        for filename in os.listdir(from_path):
            child_from = os.path.join(from_path, filename)
            child_dest = os.path.join(dest_path, filename)
            if os.path.isdir(child_from):
                generate_page(child_from, template_path, child_dest)
            elif filename.endswith(".md"):
                generate_page(child_from, template_path, child_dest[:-3] + ".html")
        return

    print(f" * {from_path} {template_path} -> {dest_path}")
    from_file = open(from_path, "r")
    markdown_content = from_file.read()
    from_file.close()

    template_file = open(template_path, "r")
    template = template_file.read()
    template_file.close()

    node = markdown_to_html_node(markdown_content)
    html = node.to_html()

    title = extract_title(markdown_content)
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html)

    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)
    to_file = open(dest_path, "w")
    to_file.write(template)


def extract_title(md: str) -> str:
    lines = md.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise ValueError("no title found")
