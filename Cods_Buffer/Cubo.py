import sys

sys.path.insert(0, "/home/fan/Documentos/Python/PROJETOS PYTHON/Formas Geométricas")

from src_apoio.HelpMatriz import seno, cose, matmult, escmult, zeroarray


raio = 7

thetax = 0.011 
thetay = 0.015
thetaz = 0.02

d = 100 # Distância da camêra em relação ao cubo
near = 10 # Quão próximo um ponto pode chegar do viewer sem sumir
far = 255 # Quão distante um ponto pode chegar do viewer sem sumir
#bottom =  # Posição da parte de baixo do Cubo
#top =  # Posição do topo do Cubo
cubeheight = 200 # Altura do Cubo
cubewidth = 200 # Comprimento do Cubo

# Posição de cada ponto do cubo em relação a origem
z_buffer = zeroarray(cubeheight, cubewidth)

# Matriz de Multiplicação XYZ
rotXYZ = [
            [cose(thetay, 100)*cose(thetaz, 100), -cose(thetay, 100)*seno(thetaz, 100), seno(thetay, 100), 0],
            [seno(thetax, 100)*seno(thetay, 100)*cose(thetaz, 100) + cose(thetax, 100)*seno(thetaz, 100), -seno(thetax, 100)*seno(thetay, 100)*seno(thetaz, 100) + cose(thetax, 100)*cose(thetaz, 100), -seno(thetax, 100)*cose(thetay, 100), 0],
            [-cose(thetax, 100)*seno(thetay, 100)*cose(thetaz, 100) + seno(thetax, 100)*seno(thetaz, 100), cose(thetax, 100)*seno(thetay, 100)*seno(thetaz, 100) + seno(thetax, 100)*cose(thetaz, 100), cose(thetax, 100)*cose(thetay, 100), 0]
            [0, 0, 0, 1]
        ]



# Tela onde será projetado
screen = pg.window.Window(fullscreen = True)



@screen.event
def on_draw():
    screen.clear()

    for i in range(-cubewidth, cubewidth, 0.15):
        for j in range(-cubeheight, cubeheight, 0.15):

    # Renderizando cada ponto
    pg.shapes.Circle(x = xl + 1920/2, y = yl + 1080/2, color = 
                     (235,0,255), radius = raio).draw()

pg.app.run()
