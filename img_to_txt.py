from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


img = Image.open("invoice_sample.png")
text = pytesseract.image_to_string(img, lang="eng")
print(text)

print("-------------------------------------------------------------------------")

data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

for i in range(len(data['text'])):
    if data['text'][i].strip():  # skip empty results
        print(f"Word: {data['text'][i]}  -->  Position: ({data['left'][i]}, {data['top'][i]})  Size: {data['width'][i]}x{data['height'][i]}")