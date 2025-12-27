import base64

text = "Đây là một câu văn dài, bạn phải giải và đọc hết tất cả để biết được điều sắp diễn ra"
text_bytes = text.encode('utf-8')
encoded = base64.b64encode(text_bytes)
print("Base64:", encoded.decode('utf-8'))

encoded_str = "xJDDonkgbMOgIG3hu5l0IGPDonUgdsSDbiBkw6BpLCBi4bqhbiBwaOG6o2kgZ2nhuqNpIHbDoCDEkeG7jWMgaOG6v3QgdOG6pXQgY+G6oyDEkeG7gyBiaeG6v3QgxJHGsOG7o2MgxJFp4buBdSBz4bqvcCBkaeG7hW4gcmE="
decoded_bytes = base64.b64decode (encoded_str)
decoded_text = decoded_bytes.decode('utf-8')
print("Văn bản gốc:", decoded_text)
