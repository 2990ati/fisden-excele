import pytesseract
from PIL import Image
import pandas as pd

# Fişten metin tanıma
def fis_oku(resim_yolu):
    image = Image.open(resim_yolu)
    text = pytesseract.image_to_string(image, lang='tur')
    return text

# Metni Excel'e yazma
def excelle_yaz(metin, excel_yolu):
    df = pd.DataFrame({"Fiş Metni": [metin]})
    df.to_excel(excel_yolu, index=False)

if __name__ == "__main__":
    metin = fis_oku("fis.png")  # Fiş resim dosyası
    excelle_yaz(metin, "cikti.xlsx")
