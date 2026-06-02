'''
Gestión de errores del compilador.

Facilita la notificación y detección de errores.
El compilador puede consultar _errors_detected para decidir si debe detenerse.
'''
from rich import print

_errors_detected = 0

def error(message, lineno=None):
    global _errors_detected
    if lineno:
        print(f'{lineno}: [red]{message}[/red]')
    else:
        print(f"[red]{message}[/red]")
    _errors_detected += 1
    
def errors_detected():
    return _errors_detected
    
def clear_errors():
    global _errors_detected
    _errors_detected = 0