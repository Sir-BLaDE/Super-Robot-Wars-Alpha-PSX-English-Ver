"""Spanish letters for every encoder of the kit: they take the half-width katakana bytes B1-C0 (see font/en_8px.txt).
Loaded at start-up by a .pth file in work/.venv (tools/src/instalar_acentos.py)."""
import encodings.cp932 as _c
LETRAS = 'áéíóúñü¿¡ÁÉÍÓÚÑÜ'
MAPA = {ord(c): bytes([0xB1 + i]).decode('cp932_orig' if False else 'shift_jis') for i, c in enumerate(LETRAS)}
_enc = _c.codec.encode
def encode(s, errors='strict'):
    return _enc(s.translate(MAPA), errors)
_reg = _c.getregentry
def getregentry():
    r = _reg()
    import codecs
    return codecs.CodecInfo(name=r.name, encode=encode, decode=r.decode, incrementalencoder=r.incrementalencoder,
                            incrementaldecoder=r.incrementaldecoder, streamreader=r.streamreader, streamwriter=r.streamwriter)
_c.getregentry = getregentry
