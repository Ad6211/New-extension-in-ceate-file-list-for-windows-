import winreg

def toggle_shellnew(extension):
    # Assure que l'extension commence par un point
    if not extension.startswith("."):
        extension = "." + extension

    base_path = f"Software\\Classes\\{extension}"
    shellnew_path = base_path + "\\ShellNew"

    try:
        # Ouvrir ou créer la clé de base
        base_key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, base_path)

        try:
            # Vérifie si ShellNew existe
            winreg.OpenKey(winreg.HKEY_CURRENT_USER, shellnew_path)
            # Si oui → suppression
            winreg.DeleteKey(winreg.HKEY_CURRENT_USER, shellnew_path)
            print(f"❌ ShellNew supprimé pour {extension}")
        except FileNotFoundError:
            # Sinon → création
            shellnew_key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, shellnew_path)
            winreg.SetValueEx(shellnew_key, "NullFile", 0, winreg.REG_SZ, "")
            winreg.CloseKey(shellnew_key)
            print(f"✅ ShellNew ajouté pour {extension}")

        winreg.CloseKey(base_key)

    except PermissionError:
        print("⛔ Permission refusée. Lance Python en admin.")

# -------- MAIN --------
ext = input("Entre l'extension (ex: .txt, html, .py) : ")
toggle_shellnew(ext)