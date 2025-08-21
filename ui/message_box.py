from PySide6.QtWidgets import QMessageBox

def show_message(parent, text, title="Message", msg_type="info"):
    """
    Display a styled QMessageBox.

    msg_type: "info", "success", "warning", "error"
    """
    msg = QMessageBox(parent)

    if msg_type == "success":
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle(title or "Success")
        msg.setStyleSheet("QLabel{color: green; font-size: 14px;} QPushButton{color: black;}")

    elif msg_type == "warning":
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle(title or "Warning")
        msg.setStyleSheet("QLabel{color: orange; font-size: 14px;} QPushButton{color: black;}")

    elif msg_type == "error":
        msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle(title or "Error")
        msg.setStyleSheet("QLabel{color: red; font-size: 14px;} QPushButton{color: black;}")

    else:  # default info
        msg.setIcon(QMessageBox.Information)
        msg.setWindowTitle(title or "Info")
        msg.setStyleSheet("QLabel{color: blue; font-size: 14px;} QPushButton{color: black;}")

    msg.setText(text)
    msg.exec()
