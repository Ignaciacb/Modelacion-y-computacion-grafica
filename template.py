import pyglet
import numpy as np
import random
from pyglet.gl import *
from pyglet.window import key

import os

root = (os.path.dirname(__file__))

from librerias.scene_graph import *
from librerias import shapes
from librerias.drawables import Model

WIDTH = 1000
HEIGHT = 1000

#Controller
class Controller(pyglet.window.Window):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.time = 0.0
        self.gameState = 0

window = Controller(WIDTH, HEIGHT, "Tarea 2")

velocidad_pajaro = 0.0    # velocidad inicial del pájaro
velocidad_fondo = 0.0     # velocidad inicial del fondo
en_juego = True           # Partmos jugando
pierde = False            # Aun no se ha perdido


if __name__ == "__main__":
    
    vertex_source = """
#version 330

in vec3 position;
in vec2 texCoord;

uniform mat4 u_model = mat4(1.0);
uniform mat4 view = mat4(1.0);
uniform mat4 projection = mat4(1.0);

out vec2 fragTexCoord;

void main() {
    fragTexCoord = texCoord;
    gl_Position = projection * view * u_model * vec4(position, 1.0f);
}
    """
    fragment_source = """
#version 330

in vec2 fragTexCoord;

out vec4 outColor;

uniform sampler2D u_texture;

void main() {
    outColor =  texture(u_texture, fragTexCoord);
    if(outColor.a < 0.1)
        discard;
}
    """

    
    vert_program = pyglet.graphics.shader.Shader(vertex_source, "vertex")
    frag_program = pyglet.graphics.shader.Shader(fragment_source, "fragment")
    pipeline = pyglet.graphics.shader.ShaderProgram(vert_program, frag_program)

    fondo_texture = Texture(root + "/assets/back.jpg")

    #Grafo de escena
    graph = SceneGraph()

    quad = Model(shapes.Square["position"], shapes.Square["uv"], index_data=shapes.Square["indices"])
    graph.add_node("bird", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/bird_body.png"), 
                   scale = [0.15, 0.1, 0.15], 
                   position=[0, 0, 0],
                   cull_face=True)
    
    graph.add_node("wing", 
                   attach_to="bird",
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/bird_wing.png"),
                   scale=[0.5, 0.5, 0.8],            
                   position=[-0.2, -0.01, 0],
                   cull_face=False
                   )
   

    # Definimos la altura del obstaculo superior
    # y el inferior como 1 - altura_obstaculo
    espacio1 = random.uniform(-1.0,1.0)
    altura = 1.5
    graph.add_node("obstaculo_superior1", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/pipe.png"),
                   scale=[0.3, 1.5, 1.0],  
                   position=[1.5, (espacio1 + altura)*0.6, 0],  # Parte fuera de la pantalla en x y en el eje y su tamaño depende del tamaño random del espacio entre ambos obstaculos 
                   cull_face=False)

    graph.add_node("obstaculo_inferior1", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/pipe.png"),
                   scale=[0.3, 1.5, 1.0],  
                   position=[1.5, (espacio1 - altura)*0.6, 0],  # Parte fuera de la pantalla en x y en el eje y su tamaño depende del tamaño random del espacio entre ambos obstaculos 
                   rotation=[0, 0, np.radians(180)], # Rotar el obstáculo en 180 grados      
                   cull_face=False)

    espacio2 = random.uniform(-1.0,1.0)
    graph.add_node("obstaculo_superior2", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/pipe.png"),
                   scale=[0.3, 1.5, 1.0],  
                   position=[2.5, (espacio2 + altura)*0.6, 0],  # Parte fuera de la pantalla en x y en el eje y su tamaño depende del tamaño random del espacio entre ambos obstaculos  
                   cull_face=False)
    
    graph.add_node("obstaculo_inferior2", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/pipe.png"),
                   scale=[0.3, 1.5, 1.0],  
                   position=[2.5, (espacio2 - altura)*0.6, 0],  # Parte fuera de la pantalla en x y en el eje y su tamaño depende del tamaño random del espacio entre ambos obstaculos  
                   rotation=[0, 0, np.radians(180)], # Rotar el obstáculo en 180 grados      
                   cull_face=False)

    espacio3 = random.uniform(-1.0,1.0)
    graph.add_node("obstaculo_superior3", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/pipe.png"),
                   scale=[0.3, 1.5, 1.0],  
                   position=[3.5, (espacio3 + altura) * 0.6, 0], # Parte fuera de la pantalla en x y en el eje y su tamaño depende del tamaño random del espacio entre ambos obstaculos  
                   cull_face=False)


    graph.add_node("obstaculo_inferior3", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=Texture(root + "/assets/pipe.png"),
                   scale=[0.3, 1.5, 1.0],  
                   position=[3.5, (espacio3 - altura)*0.6, 0], # Parte fuera de la pantalla en x y en el eje y su tamaño depende del tamaño random del espacio entre ambos obstaculos  
                   rotation=[0, 0, np.radians(180)], # Rotar el obstáculo en 180 grados      
                   cull_face=False)

#------------------------------------------------------------------------------------------------------------------------------------------------------------------

    graph.add_node("fondo1", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=fondo_texture,
                   scale=[2.0, 2.0, 1.0],
                   position=[0, 0, 0],        
                   cull_face=True)
   
    graph.add_node("fondo2", 
                   mesh=quad, 
                   pipeline=pipeline, 
                   texture=fondo_texture,
                   scale=[2.0, 2.0, 1.0],  
                   position=[2.0, 0, 0], # Parte fuera de la pantalla en x
                   cull_face=False)
    


    @window.event
    def on_draw():
        glEnable(GL_DEPTH_TEST)
        glClearColor(0.1, 0.1, 0.1, 0.0)
        window.clear()

        graph.draw()


    @window.event
    def on_key_press(symbol, modifiers):
        global velocidad_pajaro
        
        if symbol == key.SPACE: 
            # Esto se ejecutará al presionar ESPACIO
            window.gameState = en_juego
            velocidad_pajaro = 0.5 # el pajaro adquiere velocidad en el eje y
        

    #lo que va cambiando una vez que empieza el juego
    def update(dt):
        global velocidad_pajaro
        # El tiempo queda guardado en la variable window.time
        window.time += dt
        velocidad_fondo = 0.5
        velocidad_obstaculo = 0.5

        # Movimiento del ala
        angulo = np.sin(window.time * 15) * 0.4
        graph["wing"]["rotation"] = [angulo,0,0]



        # El juego comienza
        if window.gameState == en_juego:
            # Velocidad del pajaro en el eje y (1), para que se mueva hacia arriba
            velocidad_pajaro += -1*dt 
            graph["bird"]["position"][1] += velocidad_pajaro * dt 

            # Para que los fondos se muevan a la izquierda
            graph["fondo1"]["position"][0] -= velocidad_fondo * dt
            graph["fondo2"]["position"][0] -= velocidad_fondo * dt 

            # Para que los obstaculos se muevan a la izquierda
            graph["obstaculo_inferior1"]["position"][0] -= velocidad_obstaculo * dt
            graph["obstaculo_inferior2"]["position"][0] -= velocidad_obstaculo * dt
            graph["obstaculo_inferior3"]["position"][0] -= velocidad_obstaculo * dt

            graph["obstaculo_superior1"]["position"][0] -= velocidad_obstaculo * dt 
            graph["obstaculo_superior2"]["position"][0] -= velocidad_obstaculo * dt 
            graph["obstaculo_superior3"]["position"][0] -= velocidad_obstaculo * dt 

            # Ancho de la pantalla es de 2x2 (va de -1 a 1)
            # Verificar si fondo1 salió completamente de la pantalla
            if graph["fondo1"]["position"][0] <= -2.0:
                graph["fondo1"]["position"][0] = graph["fondo2"]["position"][0] + 2.0 # El fondo vuelve a aparecer por la derecha

            # Verificar si fondo2 salió completamente de la pantalla
            if graph["fondo2"]["position"][0] <= -2.0:
                graph["fondo2"]["position"][0] = graph["fondo1"]["position"][0] + 2.0 # El fondo vuelve a aparecer por la derecha

            # Verificar si obstaculo_inferior salió completamente de la pantalla
            if graph["obstaculo_inferior1"]["position"][0] <= -2.0:
                graph["obstaculo_inferior1"]["position"][0] = graph["obstaculo_inferior1"]["position"][0] + 3.2 # hacemos que una vez que sale reaparezca por la derecha
                altura_obstaculo1 = 1.5
                espacio1 = random.uniform(-1.0,1.0)  # El espacio entre ambos obstaculos será un valor aleatorio entre -1 y 1 (considerando que el tamaño de la pantalla es 2x2)
                graph["obstaculo_inferior1"]["scale"][1] = altura_obstaculo1 #Ambos obstaculos tendrán la misma altura
                graph["obstaculo_superior1"]["scale"][1] = altura_obstaculo1
                graph["obstaculo_inferior1"]["position"][1] = (espacio1 - altura_obstaculo1) * 0.6 #La posición en el eje y de los obstaculos dependerá del valor del espacio
                graph["obstaculo_superior1"]["position"][1] = (espacio1 + altura_obstaculo1)* 0.6
                graph["obstaculo_superior1"]["position"][0] = graph["obstaculo_inferior1"]["position"][0] # Coordinamos la posición en el eje x de ambos obstaculos para que estén alineados


            if graph["obstaculo_inferior2"]["position"][0] <= -2.0:
                graph["obstaculo_inferior2"]["position"][0] = graph["obstaculo_inferior2"]["position"][0] + 3.2 # hacemos que una vez que sale reaparezca por la derecha
                altura_obstaculo2 = 1.5
                espacio2 = random.uniform(-1.0,1.0)   # El espacio entre ambos obstaculos será un valor aleatorio entre -1 y 1 (considerando que el tamaño de la pantalla es 2x2)
                graph["obstaculo_inferior2"]["scale"][1] = altura_obstaculo2 #Ambos obstaculos tendrán la misma altura
                graph["obstaculo_superior2"]["scale"][1] = altura_obstaculo2
                graph["obstaculo_inferior2"]["position"][1] = (espacio2 - altura_obstaculo2) * 0.6  #La posición en el eje y de los obstaculos dependerá del valor del espacio
                graph["obstaculo_superior2"]["position"][1] = (espacio2 + altura_obstaculo2) * 0.6
                graph["obstaculo_superior2"]["position"][0] = graph["obstaculo_inferior2"]["position"][0] # Coordinamos la posición en el eje x de ambos obstaculos para que estén alineados


            if graph["obstaculo_inferior3"]["position"][0] <= -2.0:
                graph["obstaculo_inferior3"]["position"][0] = graph["obstaculo_inferior3"]["position"][0] + 3.2 # hacemos que una vez que sale reaparezca por la derecha
                altura_obstaculo3 = 1.5
                espacio3 = random.uniform(-1.0,1.0)   # El espacio entre ambos obstaculos será un valor aleatorio entre -1 y 1 (considerando que el tamaño de la pantalla es 2x2)
                graph["obstaculo_inferior3"]["scale"][1] = altura_obstaculo3 #Ambos obstaculos tendrán la misma altura
                graph["obstaculo_superior3"]["scale"][1] = altura_obstaculo3
                graph["obstaculo_inferior3"]["position"][1] = (espacio3 - altura_obstaculo3) * 0.6  #La posición en el eje y de los obstaculos dependerá del valor del espacio
                graph["obstaculo_superior3"]["position"][1] = (espacio3 + altura_obstaculo3) * 0.6
                graph["obstaculo_superior3"]["position"][0] = graph["obstaculo_inferior3"]["position"][0]  # Coordinamos la posición en el eje x de ambos obstaculos para que estén alineados
            
            if graph["bird"]["position"][1] < -1: # Si alcanza el limite de la pantalla, pierde y debe dejar de moverse
                window.gameState = pierde
  
        if window.gameState == pierde:
            # Si el pajaro pierde, se queda en la posicion inicial
            graph["bird"]["position"][1] = 0
            graph["bird"]["position"][0] = 0
            # Obstaculos vuelven a su posición inicial, para reiniciar el juego
            graph["obstaculo_inferior1"]["position"][0] = 1.5
            graph["obstaculo_inferior2"]["position"][0] = 2.5
            graph["obstaculo_inferior3"]["position"][0] = 3.5
            graph["obstaculo_superior1"]["position"][0] = 1.5
            graph["obstaculo_superior2"]["position"][0] = 2.5
            graph["obstaculo_superior3"]["position"][0] = 3.5 
            pass # Todo el el movimiento se detiene (fondo y obstaculos)

 
        graph.update()


    pyglet.clock.schedule_interval(update, 1/60)
    pyglet.app.run()

    

    
    
