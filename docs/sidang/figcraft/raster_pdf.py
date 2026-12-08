import pymupdf, sys, io
src = pymupdf.open(sys.argv[1]); out = pymupdf.open()
for p in src:
    pix = p.get_pixmap(matrix=pymupdf.Matrix(1024/p.rect.width, 1024/p.rect.width))
    jpg = pix.tobytes("jpeg", jpg_quality=int(sys.argv[3]))
    pg = out.new_page(width=p.rect.width, height=p.rect.height)
    pg.insert_image(pg.rect, stream=jpg)
out.save(sys.argv[2], garbage=4, deflate=True)


