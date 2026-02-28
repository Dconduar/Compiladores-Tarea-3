import re

# ─────────────────────────────────────────
# TABLA DE TOKENS: (patrón regex, nombre del token)
# ─────────────────────────────────────────
TOKEN_PATRON = [
    ('COMENTARIO',    r'//.*|/\*[\s\S]*?\*/|#.*'),   # ignorar comentarios
    ('NUMERO',        r'\b\d+(\.\d+)?\b'),            # enteros y decimales
    ('CADENA',        r'"[^"]*"|\'[^\']*\''),         # strings
    ('PALABRARES',    r'\b(if|else|while|for|return|int|float|string|print|def|True|False)\b'),
    ('IDENTIFICADOR', r'\b[a-zA-Z_]\w*\b'),           # variables/funciones
    ('OPERADOR',      r'[+\-*/=<>!&|]{1,2}'),         # operadores
    ('DELIMITADOR',   r'[(),;:{}\[\]]'),               # delimitadores
    ('ESPACIO',       r'\s+'),                         # espacios (ignorar)
]

def analizar(codigo):
    tokens_encontrados = []
    pos = 0

    while pos < len(codigo):
        match = None

        for tipo, patron in TOKEN_PATRON:
            regex = re.compile(patron)
            match = regex.match(codigo, pos)

            if match:
                lexema = match.group(0)

                # Ignorar comentarios y espacios
                if tipo not in ('ESPACIO', 'COMENTARIO'):
                    tokens_encontrados.append((lexema, tipo))

                pos = match.end()
                break

        if not match:
            print(f"⚠ Carácter no reconocido: '{codigo[pos]}' en posición {pos}")
            pos += 1

    return tokens_encontrados

def mostrar_tabla(tokens):
    print("\n" + "="*45)
    print(f"{'LEXEMA':<20} {'TOKEN':<20}")
    print("="*45)
    for lexema, token in tokens:
        print(f"{lexema:<20} {token:<20}")
    print("="*45)
    print(f"Total de tokens: {len(tokens)}\n")

# ─────────────────────────────────────────
# CÓDIGO DE PRUEBA (puedes cambiarlo)
# ─────────────────────────────────────────
codigo_fuente = """
// Este es un comentario que será ignorado
int x = 10;
float promedio = 3.14;
# también ignoramos esto

if (x > 5) {
    print("Hola mundo");
    return x + promedio;
}
"""

print("📄 Código fuente de entrada:")
print(codigo_fuente)

tokens = analizar(codigo_fuente)
mostrar_tabla(tokens)