import sys
from negocio.carga_inicial import cargar_todo

if __name__ == '__main__':
    cargar_todo(reiniciar='--reiniciar' in sys.argv)
