## Описание:
Web-приложение разработано в рамках тестового задания.

## Как запустить:
- Откройте в CMD директорию в которую будете устанавливать проект
- Склонируйте репозиторий командой:
```
git clone https://github.com/midirenr/FileCreator.git
```

- Перейдите в папку с проектом: 
```
cd FileCreator
```

- Создайте виртуальное окружение командой:
1) Для ubuntu/linux: ```sudo python3 -m venv venv```
2) Для windows: ```python -m venv venv```

- Активируйте виртуальное окружение командой:
1) Для ubuntu/linux: ```source venv/bin/activate```
2) Для windows: ```.\venv\Scripts\activate```

- Установите все зависимости из файла requirements.txt:
```
pip install -r requirements.txt
```
- Создайте и примените миграции:
1) ```python manage.py makemigrations```
2) ```python manage.py migrate```

- Запустите локальный сервер Django командой:
```
-python manage.py runserver
```

# Функциональные требования:
## Создать файл на Google Drive:
  
- Создать файл на Google Drive:
```
POST: /api/v1/google_drive/create/
```

- Запрос ожидает JSON по следующему шаблону:
```
{
  "name": "your_file_name",
  "data": "your_data"
}
```
- Файл создастся в папке Google Drive: https://drive.google.com/drive/folders/1xpeqKhlPADJZQz4iwu4i8Q_zefD8WW06

  
## Доп. информация:
  
- Изменить папку в которую вы хотите сохранять файл можно в настройках пакета google_drive_api изменив параметр PARENT_FOLDER_ID:
```
{BASE_DIR}/FileCreator/GoogleDriveFile/utilities/google_drive_api/settings.py

PARENT_FOLDER_ID = "your_folder_id_on_google_drive"
```
- Учтите, что у приложения должен быть доступ на запись к этой папке. Ее нужно сделать общедоступной либо разрешить к ней доступ сервисному пользователю в Google Drive.
- Сервисный пользователь по умолчанию:
```filecreator@filecreatorapi.iam.gserviceaccount.com```


## Используемые библиотеки и фреймворки:
- [Django Framework](https://www.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org)
- [Google Cloud](https://cloud.google.com)
