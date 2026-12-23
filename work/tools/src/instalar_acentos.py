"""Run once after kit_setup.sh: makes work/.venv load acentos_es.py in every tool."""
import pathlib, sysconfig
src = pathlib.Path(__file__).resolve().parent
pathlib.Path(sysconfig.get_paths()['purelib'], 'acentos_es.pth').write_text(f'{src}\nimport acentos_es\n')
