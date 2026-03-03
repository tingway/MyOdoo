import os

# 定義根目錄路徑
# base_path = r'MyOdooForTest'
base_path = os.getcwd()

# 定義要建立的子資料夾清單
subfolders = ['addons', 'config', 'postgresql', 'odoo-data']

# 1. 建立主資料夾與子資料夾
if not os.path.exists(base_path):
    os.makedirs(base_path)
for folder in subfolders:
    folder_path = os.path.join(base_path, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# 2. 建立 odoo.conf 設定檔
config_content = """[options]
addons_path = /mnt/extra-addons
data_dir = /var/lib/odoo
admin_passwd = qwerty
db_host = db
db_port = 5432
db_user = odoo
db_password = odoo
db_name = chienyi_db
# list_db = True
"""
config_file_path = os.path.join(base_path, 'config', 'odoo.conf')
with open(config_file_path, 'w', encoding='utf-8') as f:
    f.write(config_content)

# 3. 建立 docker-compose.yml 設定檔
yml_content = """services:
    db:
        image: postgres:15
        container_name: odoo18-db
        environment:
            - POSTGRES_USER=odoo
            - POSTGRES_PASSWORD=odoo
        volumes:
            - ./postgresql:/var/lib/postgresql/data
        restart: unless-stopped
    odoo:
        image: odoo:18.0
        container_name: odoo18
        depends_on:
            - db
        ports:
            - "8069:8069"
        volumes:
            - ./addons:/mnt/extra-addons
            - ./config/odoo.conf:/etc/odoo/odoo.conf
            - ./odoo-data:/var/lib/odoo
        restart: unless-stopped
"""
yml_file_path = os.path.join(base_path, 'docker-compose.yml')
with open(yml_file_path, 'w', encoding='utf-8') as f:
    f.write(yml_content)

