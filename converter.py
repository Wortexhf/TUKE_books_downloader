import fitz
import os

def rename_files(folder):
    files = [f for f in os.listdir(folder) if f.startswith('page_') and f.endswith('.png')]
    for filename in files:
        try:
            num_part = filename.replace('page_', '').replace('.png', '')
            new_name = f"page_{int(num_part):03d}.png"
            old_path = os.path.join(folder, filename)
            new_path = os.path.join(folder, new_name)
            if old_path == new_path:
                continue
            if os.path.exists(new_path):
                os.remove(new_path)
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_name}")
        except ValueError:
            continue

def images_to_pdf(folder, output_filename="final_document.pdf"):
    folder = os.path.abspath(folder)
    output_path = os.path.join(folder, output_filename)

    doc = fitz.open()
    image_files = sorted([f for f in os.listdir(folder) if f.startswith('page_') and f.endswith('.png')])

    for img in image_files:
        img_path = os.path.join(folder, img)
        imgdoc = fitz.open(img_path)
        pdfbytes = imgdoc.convert_to_pdf()
        imgpdf = fitz.open("pdf", pdfbytes)
        doc.insert_pdf(imgpdf)
        imgdoc.close()
        print(f"Added: {img}")

    doc.save(output_path)
    doc.close()
    print(f"Done! PDF saved: {output_path}")