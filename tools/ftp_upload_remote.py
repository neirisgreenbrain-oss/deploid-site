import ftplib,os,sys,zipfile,io
pw=sys.stdin.readline().strip()
ROOT='/www/deploid.ru'
z=zipfile.ZipFile('/tmp/dsite/site.zip')
ftp=ftplib.FTP_TLS('31.31.197.28',timeout=60); ftp.login('u3756006',pw); ftp.prot_p()
made=set()
for n in z.namelist():
    d=os.path.dirname(n); parts=d.split('/') if d else []
    for i in range(1,len(parts)+1):
        p=ROOT+'/'+'/'.join(parts[:i])
        if p not in made:
            try: ftp.mkd(p)
            except ftplib.error_perm: pass
            made.add(p)
    ftp.storbinary('STOR '+ROOT+'/'+n, io.BytesIO(z.read(n)))
print('uploaded',len(z.namelist()))
print(ftp.nlst(ROOT)); ftp.quit()
