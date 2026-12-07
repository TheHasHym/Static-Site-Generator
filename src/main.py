#!/usr/bin/env python3
import os
import shutil

from gencontent import generate_page

from copystatic import copy_files_recursive

dir_path_static = "./static"
dir_path_public = "./public"
dir_path_content = "./content"
template_path = "./template.html"


def main() -> None:
    print("Deleting public directory...")

    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)

    print("Generating pages...")
    generate_page(dir_path_content, template_path, dir_path_public)


main()
