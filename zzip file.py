import zipfile

with zipfile.ZipFile('file.zip','w') as myzip:
    myzip.write('Picture1www.png')
    myzip.write('Picture23.png')


 with Zipfile.ZipFile('Files.Zip','r') as my_zip:
    my_Zip.extractall('files')
    print(my_Zip.extract('practice.txt'))
    #for a in my_Zip.namelist():
    #if a =='practice.xt':
    #print(a)'''
