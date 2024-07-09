import os
from SpeakListen import speak

# Define the fixed location for documents and folders.
Documents_Location = "C:/Users/Subodh Jha/Downloads"
Folder_Location = "C:/Users/Subodh Jha/Downloads"

def create_text_document(file_name):
    # Ensure the file name ends with '.txt'
    if not file_name.endswith('.txt'):
        file_name += '.txt'

    document_path = os.path.join(Documents_Location, file_name)
    try:
        # Check if the file already exists
        if not os.path.exists(document_path):
            with open(document_path, 'w') as file:
                pass
            speak(f"Text document {file_name} created successfully at location: {document_path}")
        else:
            speak(f"A text document named {file_name} already exists.")
    except Exception as e:
        speak(f"Error creating text document: {e}")

def create_folder(folder_name):
    folder_path = os.path.join(Folder_Location, folder_name)
    try:
        # Check if the folder already exists
        if not os.path.exists(folder_path):
            os.mkdir(folder_path)
            speak(f"Folder {folder_name} created successfully at location: {folder_path}")
        else:
            speak(f"A folder named {folder_name} already exists.")
    except Exception as e:
        speak(f"Error creating folder: {e}")
