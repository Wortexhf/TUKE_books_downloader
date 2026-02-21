import os
import browser_logic
import converter

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    save_folder = os.path.join(base_dir, "downloaded_books")

    if not os.path.exists(save_folder):
        os.makedirs(save_folder)

    browser_logic.get_image(save_folder)
    browser_logic.scrolling(save_folder)
    converter.rename_files(save_folder)
    converter.images_to_pdf(save_folder)

if __name__ == "__main__":
    main()