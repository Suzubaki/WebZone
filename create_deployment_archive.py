# create_deployment_archive.py
import zipfile
import os

def create_archive():
    archive_name = 'cattle_disposal_app.zip'
    with zipfile.ZipFile(archive_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        skip_dirs = {'.git', '__pycache__', 'node_modules', 'instance', 'src', 'backups', '.aistudio'}
        skip_files = {archive_name, '.env', 'package.json', 'bun.lock', 'run_app.sh', 'metadata.json', 'get-pip.py'}
        for root, dirs, files in os.walk('.'):
            dirs[:] = [d for d in dirs if d not in skip_dirs]
            rel_root = os.path.relpath(root, '.')
            if rel_root.startswith(os.path.join('public', 'assets')):
                continue
            for file in files:
                if (
                    file in skip_files
                    or file.endswith('.zip')
                    or file.endswith('.lock')
                    or file.endswith('.pre_restore_bak')
                    or '.db' in file
                    or file.endswith('.sqlite')
                ):
                    continue
                file_path = os.path.join(root, file)
                zipf.write(file_path, os.path.relpath(file_path, '.'))
    print(f"Архив {archive_name} успешно создан!")

if __name__ == '__main__':
    create_archive()
