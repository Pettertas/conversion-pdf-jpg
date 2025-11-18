from itertools import count

import pages
from pdf2image import convert_from_path

pdf_file="kkk.pdf"
pages =convert_from_path(pdf_file)
img= pdf_file.replace("pdf","jpg")

count=0
for page in pages:
    count+=1
    jpeg= img+"_"+str(count)+".jpeg"
    page.save('output.jpg', "JPEG")