from create_excel_file import create_excel_file
from upload_to_s3 import upload_to_s3

filepath = create_excel_file()
upload_to_s3(filepath=filepath)