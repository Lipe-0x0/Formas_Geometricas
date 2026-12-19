import sys

sys.path.insert(0, "/home/fan/Documentos/Python/PROJETOS PYTHON/Formas Geométricas")

from src_apoio.HelpMatriz import seno, cose, matmult, escmult, zeroarray
import pyglet as pg

# ------------------------ Funções Auxiliares -----------------------
def range_float(start, stop, step):
    while start < stop:
        yield start
        start+=step

def prof_rot(i, j, k, zbf, PP_rot, cor):
    prof = matmult(PP_rot, [i, j, k, 1])
    
    # Armazenando 1/(d-w) como ooz, onde w = z_rotacionado
    ooz = 1/(d - prof[3])
    
    # Multiplicando vetor por ooz
    prof = escmult(prof, ooz)

    # Salvando valores de X e Y projetados
    xp = prof[0]
    yp = prof[1]

    # Atualizando índices de ZBuffer a partir de xp e yp como índices 
    Ix = int(200/2 + xp)
    Iy = int(200/2 + yp)


    if 0 <= Ix <= 199 and 0 <= Iy <= 199:
        if ooz > zbf[Ix][Iy]:
            zbf[Ix][Iy] = ooz
            # Renderizando Amostra
            pg.shapes.Circle(xp + 1920/2, yp + 1080/2, radius = raio, color = cor).draw()


# ------------------------- Valores e Matrizes ------------------------
raio = 1

thetax = 0
thetay = 0
thetaz = 0


d = 400
near = 300 # near < d - R
far = 746.41 # far > d + R
CubeWidth = 80 # Comprimento do Cubo (Todos os lados são iguais)


# ---------------------------- Canva ------------------------------
# Tela onde será projetado
screen = pg.window.Window(fullscreen = True)


@screen.event
def on_draw():
    global thetax, thetay, thetaz
    # Incrementando ângulos
    thetax += 0.015
    thetay += 0.017
    thetaz += 0.011

    # Matriz de Multiplicação Perspectiva em profundidade  mesclado com a de rotação XYZ
    MPP_rot = [
            [near*cose(thetay, 100)*cose(thetaz, 100),
             near*-cose(thetay, 100)*seno(thetaz, 100),
             near*seno(thetay, 100), 0],
            [near*(seno(thetax, 100)*seno(thetay, 100)*cose(thetaz, 100) + cose(thetax, 100)*seno(thetaz, 100)),
             near*(-seno(thetax, 100)*seno(thetay, 100)*seno(thetaz, 100) + cose(thetax, 100)*cose(thetaz, 100)),
             near*-seno(thetax, 100)*cose(thetay, 100), 0],
            [(far+near)*(-cose(thetax, 100)*seno(thetay, 100)*cose(thetaz, 100) + seno(thetax, 100)*seno(thetaz, 100)),
             (far+near)*(cose(thetax, 100)*seno(thetay, 100)*seno(thetaz, 100) + seno(thetax, 100)*cose(thetaz, 100)),
             (far+near)*cose(thetax, 100)*cose(thetay, 100), -far*near],
            [-cose(thetax, 100)*seno(thetay, 100)*cose(thetaz, 100) + seno(thetax, 100)*seno(thetaz, 100),
             cose(thetax, 100)*seno(thetay, 100)*seno(thetaz, 100) + seno(thetax, 100)*cose(thetaz, 100),
             cose(thetax, 100)*cose(thetay, 100), 0]
        ]

    # Espaço que armazena distância de cada pixel(amostra)
    ZBuffer = zeroarray(200, 200)
    screen.clear()

    for i in range_float(-CubeWidth, CubeWidth, 0.9):
        for j in range_float(-CubeWidth, CubeWidth, 0.9):
            prof_rot(i, j, CubeWidth, zbf = ZBuffer, PP_rot = MPP_rot, cor = (230, 0, 255)) # Frente            
            prof_rot(i, j, -CubeWidth, zbf = ZBuffer, PP_rot = MPP_rot, cor = (0, 0, 255)) # Trás

pg.app.run()
