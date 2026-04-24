import importlib
import importlib.metadata
import questionary
from questionary import Style
import sys
import os
import time
import subprocess

custom_style = Style([
    ('pointer', 'fg:#00FF00 bold'),
    ('highlighted', 'fg:#00FF00 bold'),
    ('question', 'fg:#FFFF00 bold'),
    ('answer', 'fg:#00FFFF bold'),
])


class BaseInspector:
    def __init__(self):
        self.style = custom_style

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')


class LibInspector(BaseInspector):
    def __init__(self):
        super().__init__()

    def get_installed_libs(self):
        return sorted([dist.metadata['Name'] for dist in importlib.metadata.distributions()])

    def install_library(self):
        super().clear_screen()
        lib_name = questionary.text("Enter library name to install:", style=self.style).ask()
        if lib_name:
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", lib_name])
                time.sleep(1)
            except Exception as e:
                print(f"Error: {e}")
                input("Press enter...")

    def uninstall_library(self, lib_name):
        super().clear_screen()
        confirm = questionary.confirm(f"Are you sure you want to uninstall {lib_name}?", default=False, style=self.style).ask()
        if confirm:
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "uninstall", "-y", lib_name])
                time.sleep(1)
            except Exception as e:
                print(f"Error: {e}")
                input("Press enter...")

    def inspect_library(self, lib_name):
        super().clear_screen()
        try:
            module = importlib.import_module(lib_name)
            methods = [m for m in dir(module) if not m.startswith('_')]
            if not methods: methods = ["No public methods found."]

            choice = questionary.select(
                f"Library: {lib_name}",
                choices=["[!] UNINSTALL THIS LIB", "<-- BACK", questionary.Separator()] + methods,
                style=self.style
            ).ask()

            if choice == "[!] UNINSTALL THIS LIB":
                self.uninstall_library(lib_name)
        except Exception as e:
            print(f"Export error: {e}")
            input("Press enter...")

    def run(self):
        while True:
            super().clear_screen()
            libs = self.get_installed_libs()

            option = questionary.select(
                "Main menu:",
                choices=[
                            "[+] INSTALL NEW LIBRARY",
                            "exit",
                            questionary.Separator()
                        ] + libs,
                style=self.style
            ).ask()

            if option == "exit" or option is None:
                sys.exit()
            elif option == "[+] INSTALL NEW LIBRARY":
                self.install_library()
            else:
                self.inspect_library(option)


if __name__ == "__main__":
    app = LibInspector()
    app.run()
