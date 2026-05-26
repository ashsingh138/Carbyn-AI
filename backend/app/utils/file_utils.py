import os
import time


def ensure_directory_exists(
    directory: str
):

    os.makedirs(
        directory,
        exist_ok=True
    )


def cleanup_file(
    file_path: str
):

    try:

        if (
            file_path and
            os.path.exists(file_path)
        ):

            # Small delay for Windows file release
            time.sleep(0.5)

            os.remove(file_path)

    except Exception as e:

        print(
            f"Cleanup warning: {str(e)}"
        )