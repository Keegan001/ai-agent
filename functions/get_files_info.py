import os

def get_files_info(working_directory, directory="."):
    if(not os.path.abspath(os.path.join(working_directory, directory)).startswith(os.path.abspath(working_directory))):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if(not os.path.isdir(os.path.abspath(os.path.join(working_directory, directory)))):
        return f'Error: "{directory}" is not a directory'
    res = ''
    for file in os.listdir(os.path.join(working_directory, directory)):
        res += f"\n- {file}: file_size={os.path.getsize(os.path.join(working_directory, directory,file))} bytes, is_dir={os.path.isdir(os.path.join(working_directory, directory,file))}"
    return res