import zipfile
path = 'sales_dashboard.zip'
with zipfile.ZipFile(path) as z:
    print('ZIP contents:')
    for name in z.namelist():
        print(name)
