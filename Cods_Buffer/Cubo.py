import sys

sys.path.insert(0, "/home/fan/Documentos/Python/PROJETOS PYTHON/Formas Geométricas")

from src_apoio.HelpMatriz import seno, cose, matmult, escmult, zeroarray
import pyglet as pg

# ------------------------ Funções Auxiliares -----------------------
def range_float(start, stop, step):
    while start < stop:
        yield start
        start+=step

def prof_rot(i, j, k, zbf, Mrot):
    prof = matmult(PP, matmult(Mrot, [i, j, k, 1]))
    
    # Armazenando 1/(d-w) como ooz, onde w = z_rotacionado
    ooz = 1/(d - prof[3])
    
    # Multiplicando vetor por ooz
    prof = escmult(prof, ooz)

    # Salvando valores de X e Y projetados
    xp = prof[0]
    yp = prof[1]

    # Atualizando índices de ZBuffer a partir de xp e yp como índices 
    Ix = int(1920/2 + xp)
    Iy = int(1080/2 + yp)

    if ooz > zbf[Ix][Iy]:
        zbf[Ix][Iy] = ooz
        # Renderizando Amostra
        pg.shapes.Circle(xp + 1920/2, yp + 1080/2, radius = raio).draw()


# ------------------------- Valores e Matrizes ------------------------
raio = 1

thetax = 0 
thetay = 0
thetaz = 0


d = 200
near = 61 # near < d - R
far = 369 # far > d + R
CubeWidth = 80 # Comprimento do Cubo (Todos os lados são iguais)


# Matriz de Perspectiva Profundiade
PP = [
        [near, 0, 0, 0],
        [0, near, 0, 0],
        [0, 0, far+near, -near*far],
        [0, 0, 1, 0]
    ]


# ---------------------------- Canva ------------------------------
# Tela onde será projetado
screen = pg.window.Window(fullscreen = True)



@screen.event
def on_draw():
    global thetax, thetay, thetaz
    # Incrementando ângulos
    thetax += 0.05
    thetay += 0.02
    thetaz += 0.01

    # Matriz de Multiplicação XYZ
    rotXYZ = [
            [cose(thetay, 100)*cose(thetaz, 100), -cose(thetay, 100)*seno(thetaz, 100), seno(thetay, 100), 0],
            [seno(thetax, 100)*seno(thetay, 100)*cose(thetaz, 100) + cose(thetax, 100)*seno(thetaz, 100), -seno(thetax, 100)*seno(thetay, 100)*seno(thetaz, 100) + cose(thetax, 100)*cose(thetaz, 100), -seno(thetax, 100)*cose(thetay, 100), 0],
            [-cose(thetax, 100)*seno(thetay, 100)*cose(thetaz, 100) + seno(thetax, 100)*seno(thetaz, 100), cose(thetax, 100)*seno(thetay, 100)*seno(thetaz, 100) + seno(thetax, 100)*cose(thetaz, 100), cose(thetax, 100)*cose(thetay, 100), 0],
            [0, 0, 0, 1]
        ]

    # Espaço que armazena distância de cada pixel(amostra)
    ZBuffer = zeroarray(1920, 1080)
    screen.clear()

    for i in range_float(-CubeWidth, CubeWidth, 0.5):
        for j in range_float(-CubeWidth, CubeWidth, 0.5):
            prof_rot(i, j, CubeWidth, zbf = ZBuffer, Mrot = rotXYZ) # Frente            
            prof_rot(i, j, -CubeWidth, zbf = ZBuffer, Mrot = rotXYZ) # Trás

pg.app.run()
