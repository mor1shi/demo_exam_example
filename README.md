python3 -m venv .venv
source .venv/bin/activate
pip install PySide6 PyMySQL

pyside6-designer # Запускает дизайнер форм
pyside6-uic название-файла.ui -o название-файла.py № генерирует py форму из ui

pyside6-rcc название-файла.qrc -o название-файла.py # если етсь шрифты или иконки 