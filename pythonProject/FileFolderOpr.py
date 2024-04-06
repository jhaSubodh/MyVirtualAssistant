import os
from SpeakListen import speak


# Define the fixed location for documents and folders.
Documents_Location = "C:/Users/Lenovo/Desktop"
Folder_Location = "C:/Users/Lenovo/Desktop"


def create_text_document(file_name):
    try:
        document_path = os.path.join(Documents_Location, file_name)
        with open(document_path, 'w') as file:
            pass
        print(f"Text document {file_name} created successfully at location: {document_path}")
    except Exception as e:
        print(f"Error creating text document: {e}")


def create_folder(folder_name):
    try:
        folder_path = os.path.join(Folder_Location, folder_name)
        os.mkdir(folder_path)
        print(f"Folder {folder_name} created successfully at location: {folder_path}")
    except Exception as e:
        speak(f"Error creating folder: {e}")
