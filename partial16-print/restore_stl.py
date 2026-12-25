import base64,gzip,tarfile,io,pathlib
p=pathlib.Path(__file__).parent
data=gzip.decompress(base64.b64decode((p/'STL.tar.gz.b64').read_bytes()))
with tarfile.open(fileobj=io.BytesIO(data)) as t: t.extractall(p)
print('restored',len(list((p/'STL').glob('*.stl'))),'STL')
