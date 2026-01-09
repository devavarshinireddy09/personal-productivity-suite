import os
import shutil
class FileOrganizer:
    pass
class FileOrganizer:
    def __init__(self):
        self.file_types = {
            "Documents": [".pdf", ".docx", ".txt"],
            "Images": [".jpg", ".png", ".jpeg"],
            "Videos": [".mp4", ".mkv"],
            "Music": [".mp3"],
            "Others": []
        }

    def organize(self, path):
        for file in os.listdir(path):
            file_path = os.path.join(path, file)

            if os.path.isfile(file_path):
                moved = False
                for folder, extensions in self.file_types.items():
                    if extensions and file.lower().endswith(tuple(extensions)):
                        folder_path = os.path.join(path, folder)
                        os.makedirs(folder_path, exist_ok=True)
                        shutil.move(file_path, os.path.join(folder_path, file))
                        moved = True
                        break

                if not moved:
                    other_path = os.path.join(path, "Others")
                    os.makedirs(other_path, exist_ok=True)
                    shutil.move(file_path, os.path.join(other_path, file))
