import logging
import sly
from rich import print

from lexer  import Lexer
from errors import error, errors_detected
import model # Importamos el archivo, aunque de momento esté vacío

class Parser(sly.Parser):
    log = logging.getLogger()
    log.setLevel(logging.ERROR)
    expected_shift_reduce = 1
    debugfile = 'grammar.txt'
    
    tokens = Lexer.tokens
    
    # =================================================
    # PROGRAMA
    # =================================================
    @_("decl_list")
    def prog(self, p):
        pass
    
    # =================================================
    # LISTAS DE DECLARACIONES
    # =================================================
    @_("decl decl_list")
    def decl_list(self, p):
        pass
        
    @_("empty")
    def decl_list(self, p):
        pass
        
    # =================================================
    # DECLARACIONES
    # =================================================
    @_("ID ':' type_simple ';'")
    def decl(self, p):
        pass
        
    @_("ID ':' type_array_sized ';'")
    def decl(self, p):
        pass
        
    @_("ID ':' type_func ';'")
    def decl(self, p):
        pass
        
    @_("decl_init")
    def decl(self, p):
        pass
        
    # === DECLARACIONES con inicialización ===
    @_("ID ':' type_simple '=' expr ';'")
    def decl_init(self, p):
        pass
        
    @_("ID ':' CONSTANT '=' expr ';'")
    def decl_init(self, p):
        pass
        
    @_("ID ':' type_array_sized '=' '{' opt_expr_list '}' ';'")
    def decl_init(self, p):
        pass
        
    @_("ID ':' type_func '=' '{' opt_stmt_list '}'")
    def decl_init(self, p):
        pass
        
    # =================================================
    # STATEMENTS
    # =================================================
    @_("stmt_list")
    def opt_stmt_list(self, p):
        pass
        
    @_("empty")
    def opt_stmt_list(self, p):
        pass
        
    @_("stmt stmt_list")
    def stmt_list(self, p):
        pass
        
    @_("stmt")
    def stmt_list(self, p):
        pass
        
    @_("open_stmt")
    @_("closed_stmt")
    def stmt(self, p):
        pass

    @_("if_stmt_closed")
    @_("for_stmt_closed")
    @_("while_stmt_closed")
    @_("simple_stmt")
    def closed_stmt(self, p):
        pass

    @_("if_stmt_open")
    @_("for_stmt_open")
    @_("while_stmt_open")
    def open_stmt(self, p):
        pass

    # -------------------------------------------------
    # IF
    # -------------------------------------------------
    @_("IF '(' opt_expr ')'")
    def if_cond(self, p):
        pass
        
    @_("if_cond closed_stmt ELSE closed_stmt")
    def if_stmt_closed(self, p):
        pass
        
    @_("if_cond stmt")
    def if_stmt_open(self, p):
        pass
        
    @_("if_cond closed_stmt ELSE if_stmt_open")
    def if_stmt_open(self, p):
        pass
        
    # -------------------------------------------------
    # FOR
    # -------------------------------------------------
    @_("FOR '(' opt_expr ';' opt_expr ';' opt_expr ')'")
    def for_header(self, p):
        pass
        
    @_("for_header open_stmt")
    def for_stmt_open(self, p):
        pass
        
    @_("for_header closed_stmt")
    def for_stmt_closed(self, p):
        pass
        
    # -------------------------------------------------
    # WHILE
    # -------------------------------------------------
    @_("WHILE '(' opt_expr ')'")
    def while_cond(self, p):
        pass
        
    @_("while_cond open_stmt")
    def while_stmt_open(self, p):
        pass
        
    @_("while_cond closed_stmt")
    def while_stmt_closed(self, p):
        pass
        
    # -------------------------------------------------
    # SIMPLE STATEMENTS
    # -------------------------------------------------
    @_("print_stmt")
    @_("return_stmt")
    @_("break_stmt")
    @_("continue_stmt")
    @_("block_stmt")
    @_("decl")
    @_("expr ';'")
    def simple_stmt(self, p):
        pass

    @_("PRINT opt_expr_list ';'")
    def print_stmt(self, p):
        pass
        
    @_("RETURN opt_expr ';'")
    def return_stmt(self, p):
        pass

    @_("BREAK ';'")
    def break_stmt(self, p):
        pass

    @_("CONTINUE ';'")
    def continue_stmt(self, p):
        pass

    @_("'{' stmt_list '}'")
    def block_stmt(self, p):
        pass
        
    # =================================================
    # EXPRESIONES
    # =================================================
    @_("empty")
    def opt_expr_list(self, p):
        pass
        
    @_("expr_list")
    def opt_expr_list(self, p):
        pass
        
    @_("expr ',' expr_list")
    def expr_list(self, p):
        pass
        
    @_("expr")
    def expr_list(self, p):
        pass
        
    @_("empty")
    def opt_expr(self, p):
        pass
        
    @_("expr")
    def opt_expr(self, p):
        pass
        
    # -------------------------------------------------
    # PRIMARY
    # -------------------------------------------------
    @_("expr1")
    def expr(self, p):
        pass
        
    @_("lval  '='  expr1")
    @_("lval ADDEQ expr1")
    @_("lval SUBEQ expr1")
    @_("lval MULEQ expr1")
    @_("lval DIVEQ expr1")
    @_("lval MODEQ expr1")
    def expr1(self, p):
        pass
        
    @_("expr2")
    def expr1(self, p):
        pass
        
    # ----------- LVALUES -------------------
    @_("ID")
    def lval(self, p):
        pass
        
    @_("ID index")
    def lval(self, p):
        pass
        
    # -------------------------------------------------
    # OPERADORES
    # -------------------------------------------------
    @_("expr2 LOR expr3")
    def expr2(self, p):
        pass
        
    @_("expr3")
    def expr2(self, p):
        pass
        
    @_("expr3 LAND expr4")
    def expr3(self, p):
        pass
        
    @_("expr4")
    def expr3(self, p):
        pass
        
    @_("expr4 EQ expr5")
    @_("expr4 NE expr5")
    @_("expr4 LT expr5")
    @_("expr4 LE expr5")
    @_("expr4 GT expr5")
    @_("expr4 GE expr5")
    def expr4(self, p):
        pass

    @_("expr5")
    def expr4(self, p):
        pass
        
    @_("expr5 '+' expr6")
    @_("expr5 '-' expr6")
    def expr5(self, p):
        pass
        
    @_("expr6")
    def expr5(self, p):
        pass
        
    @_("expr6 '*' expr7")
    @_("expr6 '/' expr7")
    @_("expr6 '%' expr7")
    def expr6(self, p):
        pass
        
    @_("expr7")
    def expr6(self, p):
        pass
        
    @_("expr7 '^' expr8")
    def expr7(self, p):
        pass
        
    @_("expr8")
    def expr7(self, p):
        pass
        
    @_("'-' expr8")
    @_("'!' expr8")
    def expr8(self, p):
        pass

    @_("expr9")
    def expr8(self, p):
        pass

    @_("postfix")
    def expr9(self, p):
        pass

    @_("primary")
    def postfix(self, p):
        pass

    @_("postfix INC")
    def postfix(self, p):
        pass

    @_("postfix DEC")
    def postfix(self, p):
        pass

    @_("prefix")
    def primary(self, p):
        pass

    @_("INC prefix")
    def prefix(self, p):
        pass

    @_("DEC prefix")
    def prefix(self, p):
        pass

    @_("group")
    def prefix(self, p):
        pass
        
    @_("'(' expr ')'")
    def group(self, p):
        pass
        
    @_("ID '(' opt_expr_list ')'")
    def group(self, p):
        pass
        
    @_("ID index")
    def group(self, p):
        pass
        
    @_("factor")
    def group(self, p):
        pass
        
    # INDICE DE ARREGLO
    @_("'[' expr ']'")
    def index(self, p):
        pass
    
    # -------------------------------------------------
    # FACTORES
    # -------------------------------------------------
    @_("ID")
    def factor(self, p):
        pass
        
    @_("INTEGER_LITERAL")
    def factor(self, p):
        pass
        
    @_("FLOAT_LITERAL")
    def factor(self, p):
        pass
        
    @_("CHAR_LITERAL")
    def factor(self, p):
        pass
        
    @_("STRING_LITERAL")
    def factor(self, p):
        pass
        
    @_("TRUE", "FALSE")
    def factor(self, p):
        pass
        
    # =================================================
    # TIPOS
    # =================================================
    @_("INTEGER")
    @_("FLOAT")
    @_("BOOLEAN")
    @_("CHAR")
    @_("STRING")
    @_("VOID")
    def type_simple(self, p):
        pass
        
    @_("ARRAY '[' ']' type_simple")
    @_("ARRAY '[' ']' type_array")
    def type_array(self, p):
        pass
        
    @_("ARRAY index type_simple")
    @_("ARRAY index type_array_sized")
    def type_array_sized(self, p):
        pass
        
    @_("FUNCTION type_simple '(' opt_param_list ')'")
    @_("FUNCTION type_array_sized '(' opt_param_list ')'")
    def type_func(self, p):
        pass
        
    @_("empty")
    def opt_param_list(self, p):
        pass
        
    @_("param_list")
    def opt_param_list(self, p):
        pass
        
    @_("param_list ',' param")
    def param_list(self, p):
        pass
        
    @_("param")
    def param_list(self, p):
        pass
        
    @_("ID ':' type_simple")
    def param(self, p):
        pass
        
    @_("ID ':' type_array")
    def param(self, p):
        pass
        
    @_("ID ':' type_array_sized")
    def param(self, p):
        pass
        
    # =================================================
    # UTILIDAD: EMPTY / ERROR
    # =================================================
    @_("")
    def empty(self, p):
        pass
        
    def error(self, p):
        lineno = p.lineno if p else 'EOF'
        value = repr(p.value) if p else 'EOF'
        error(f'Error sintáctico en {value}', lineno)

# ===================================================
# Ejecución del parser
# ===================================================
def parse(txt):
    l = Lexer()
    p = Parser()
    return p.parse(l.tokenize(txt))
    
if __name__ == '__main__':
    import sys
    
    if sys.platform != 'ios':
        if len(sys.argv) != 2:
            raise SystemExit("Usage: python parser.py <filename>")
        filename = sys.argv[1]
    else:
        from file_picker import file_picker_dialog
        filename = file_picker_dialog(
            title='Seleccionar un archivo',
            root_dir='./test/',
            file_pattern='^.*[.]bminor'
        )
        
    if filename:
        txt = open(filename, encoding='utf-8').read()
        parse(txt)
        
        if not errors_detected():
            print("[green]Análisis sintáctico completado sin errores.[/green]")
        else:
            print(f"[red]Se encontraron {errors_detected()} errores sintácticos.[/red]")