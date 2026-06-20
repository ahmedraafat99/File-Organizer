import os
import shutil

file_path = os.path.dirname(os.path.realpath(__file__))

folders = {
    "images": (".png", ".jpg", ".jpeg", ".webp"),
    "pdf": (".pdf",),
    "microsoft": (".csv", ".docx", ".xlsx", ".pptx"),
    "videos": (".mp4", ".mkv", ".avi", ".mov"),
    "audio": (".mp3", ".wav", ".aac"),
    "archives": (".zip", ".rar", ".7z"),
    "code": (".py", ".sql", ".ipynb", ".html", ".css", ".js")
}


def organize_files(folder_name, extensions):
    folder_path = os.path.join(file_path, folder_name)

    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

    moved_files = 0
    skipped_files = 0

    for filename in os.listdir(file_path):

        if filename.lower().endswith(extensions):

            source = os.path.join(file_path, filename)
            destination = os.path.join(folder_path, filename)

            # تخطي الملف إذا كان موجوداً بالفعل
            if os.path.exists(destination):
                print(f"Skipped: {filename} already exists")
                skipped_files += 1
                continue

            shutil.move(source, destination)
            moved_files += 1

    print(
        f"{folder_name}: {moved_files} moved | {skipped_files} skipped"
    )


for folder, extensions in folders.items():
    organize_files(folder, extensions)

print("\nOrganization completed successfully!")