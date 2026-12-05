"""Выкладка сайта на хостинг reg.ru (Хост-Лайт, u3756006, /www/deploid.ru).

Запуск из корня репозитория:
    secret get REGRU_FTP_PASSWORD | py -3.13 tools/deploy_regru.py
FTP (порт 21) с ВМ закрыт, поэтому архив едет на сервер spb и оттуда заливается по FTPS.
Старые файлы на хостинге не удаляются.
"""
import subprocess, sys, zipfile

SKIP = {'CNAME', 'README.md', 'CLAUDE.local.md', '.gitignore'}
files = [f for f in subprocess.check_output(['git', 'ls-files'], text=True).split()
         if f not in SKIP and not f.startswith(('tools/', '.github/'))]
with zipfile.ZipFile('site.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f)
pw = sys.stdin.readline().strip()
subprocess.check_call(['ssh', 'spb', 'mkdir -p /tmp/dsite'])
subprocess.check_call(['scp', '-q', 'site.zip', 'tools/ftp_upload_remote.py', 'spb:/tmp/dsite/'])
subprocess.run(['ssh', 'spb', 'python3 /tmp/dsite/ftp_upload_remote.py; rm -rf /tmp/dsite'], input=pw + '\n', text=True, check=True)
subprocess.call(['rm', '-f', 'site.zip'])
