import re  
import tkinter as tk
import sympy
import random

def FnValidar():
    cod = input_editor.get("1.0", "end-1c")
    variables_declaradas = {}
    array_error = []
    lineas = cod.split("\n")
   
    for i, linea in enumerate(lineas):
        linea = linea.strip()
        if not linea:
            continue 

        # Declaración de variables
        match = re.match(r'^([a-z]\w*)\s+(Entero|Texto|Real);$', linea)
        if match:
            variable, tipo = match.group(1), match.group(2)
            if variable in variables_declaradas:
                mensajes_duplicado = [
                    f"Línea {i + 1}: Aja cuadro, te la cagaste con '{variable}', ya ta' declarada",
                    f"Línea {i + 1}: Ey calidad, esa variable '{variable}' ta' repetida, no seas calilla",
                    f"Línea {i + 1}: Apué, ya metiste '{variable}' antes, ta' achicopalao o qué",
                    f"Línea {i + 1}: Cule chicharrón, '{variable}' ya existe en el combo",
                    f"Línea {i + 1}: Barro hermano, '{variable}' ta' más repetida que boli en verano"
                ]
                array_error.append(random.choice(mensajes_duplicado))
            elif not variable[0].islower():
                mensajes_mayuscula = [
                    f"Línea {i + 1}: Las variables van en minúscula, no seas chambón",
                    f"Línea {i + 1}: Esa mayúscula ta' más corroncho, cuadro",
                    f"Línea {i + 1}: Dale que las variables empiezan chiquitas, añoñí",
                    f"Línea {i + 1}: Cule error con la mayúscula, ta' coleto eso",
                    f"Línea {i + 1}: Apué, nada de mayúsculas al inicio hermano"
                ]
                array_error.append(random.choice(mensajes_mayuscula))
            variables_declaradas[variable] = tipo

        # asignación de variables a otras variables del mismo tipo
        elif re.match(r'^([a-z]\w*)\s*=\s*([a-z]\w*)\s*;$', linea):
            var_destino, var_origen = re.search(r'^([a-z]\w*)\s*=\s*([a-z]\w*)\s*;$', linea).groups()
            if var_destino not in variables_declaradas:
                mensajes_no_existe = [
                    f"Línea {i + 1}: La variable '{var_destino}' es pura carreta, no existe",
                    f"Línea {i + 1}: Aja, '{var_destino}' no ta' en el combo cuadro",
                    f"Línea {i + 1}: Barro esa variable '{var_destino}', ta' achicopalao",
                    f"Línea {i + 1}: Cule problema con '{var_destino}', no la has declarado",
                    f"Línea {i + 1}: Ey calidad, '{var_destino}' es un chicharrón, no existe"
                ]
                array_error.append(random.choice(mensajes_no_existe))
            elif var_origen not in variables_declaradas:
                mensajes_origen_no_existe = [
                    f"Línea {i + 1}: La variable '{var_origen}' tampoco ta' declarada, cagársela total",
                    f"Línea {i + 1}: Barro cuadro, '{var_origen}' no existe en el combo",
                    f"Línea {i + 1}: Apué, '{var_origen}' es pura carreta hermano",
                    f"Línea {i + 1}: Cule chicharrón, '{var_origen}' no ta' registrada",
                    f"Línea {i + 1}: Ey, '{var_origen}' ta' más perdida que chancleta en playa"
                ]
                array_error.append(random.choice(mensajes_origen_no_existe))
            elif variables_declaradas[var_destino] != variables_declaradas[var_origen]:
                mensajes_tipos_diferentes = [
                    f"Línea {i + 1}: Los tipos no cuadran, ta' más arrayúo que un bollón",
                    f"Línea {i + 1}: Cule error, los tipos están más chambón",
                    f"Línea {i + 1}: Aja cuadro, esos tipos ta' más corroncho",
                    f"Línea {i + 1}: Barro esa asignación, los tipos no son bacano",
                    f"Línea {i + 1}: Te la cagaste con los tipos, ta' achicopalao eso"
                ]
                array_error.append(random.choice(mensajes_tipos_diferentes))

        # asignación de valores utilizando Captura
        elif re.match(r'^([a-z]\w*)\s*=\s*Captura\.(Entero|Texto|Real)\(\);$', linea):
            variable, tipo_captura = re.search(r'^([a-z]\w*)\s*=\s*Captura\.(Entero|Texto|Real)\(\);$', linea).groups()
            if variable not in variables_declaradas:
                mensajes_captura_no_existe = [
                    f"Línea {i + 1}: Ey cuadro, '{variable}' no ta' declarada, pura carreta",
                    f"Línea {i + 1}: Apué, esa variable '{variable}' no existe hermano",
                    f"Línea {i + 1}: Cule problema, '{variable}' no ta' en el combo",
                    f"Línea {i + 1}: Barro eso, '{variable}' ta' más perdida que billullo",
                    f"Línea {i + 1}: Aja calidad, '{variable}' es un chicharrón sin declarar"
                ]
                array_error.append(random.choice(mensajes_captura_no_existe))
            elif variables_declaradas[variable] != tipo_captura:
                mensajes_captura_tipos = [
                    f"Línea {i + 1}: Cule vaina con los tipos, ta' más arrebatao",
                    f"Línea {i + 1}: Los tipos no cuadran, te la cagaste cuadro",
                    f"Línea {i + 1}: Barro ese Captura, los tipos están chambón",
                    f"Línea {i + 1}: Aja, los tipos ta' más corroncho que coleto",
                    f"Línea {i + 1}: Apué hermano, esos tipos no son bacano"
                ]
                array_error.append(random.choice(mensajes_captura_tipos))
        
        # asignación de valores
        elif re.match(r'^([a-z]\w*)\s*=\s*(\d+|\d+\.\d+|"[^"]*")\s*;$', linea):
            variable, valor = re.search(r'^([a-z]\w*)\s*=\s*(\d+|\d+\.\d+|"[^"]*")\s*;$', linea).groups()
            if variable not in variables_declaradas:
                mensajes_valor_no_existe = [
                    f"Línea {i + 1}: Ey cuadro, '{variable}' no ta' en el combo",
                    f"Línea {i + 1}: Aja calidad, '{variable}' no existe, pura carreta",
                    f"Línea {i + 1}: Barro hermano, '{variable}' ta' achicopalao",
                    f"Línea {i + 1}: Cule problema, '{variable}' no ta' declarada",
                    f"Línea {i + 1}: Apué, '{variable}' es un chicharrón sin resolver"
                ]
                array_error.append(random.choice(mensajes_valor_no_existe))
            elif (variables_declaradas[variable] == "Entero" and not valor.isnumeric()) or \
                (variables_declaradas[variable] == "Texto" and not (valor.startswith('"') and valor.endswith('"'))) or \
                (variables_declaradas[variable] == "Real" and not (re.match(r'^\d+(\.\d+)?$', valor))):
                mensajes_tipo_incorrecto = [
                    f"Línea {i + 1}: Qué corroncho, el valor pa' '{variable}' ta' más chambón",
                    f"Línea {i + 1}: Cule error, ese valor no cuadra con '{variable}'",
                    f"Línea {i + 1}: Barro cuadro, el tipo de '{variable}' ta' arrebatao",
                    f"Línea {i + 1}: Aja, el valor pa' '{variable}' ta' más coleto",
                    f"Línea {i + 1}: Te la cagaste con el valor de '{variable}', añoñí"
                ]
                array_error.append(random.choice(mensajes_tipo_incorrecto))

        # Validación de operaciones matemáticas
        elif re.match(r'^([a-z]\w*)\s*=\s*(.*)\s*;$', linea):
            variable, operacion = re.search(r'^([a-z]\w*)\s*=\s*(.*)\s*;$', linea).groups()
            if variable not in variables_declaradas:
                mensajes_op_no_existe = [
                    f"Línea {i + 1}: Añoñí, '{variable}' es pura carreta, no existe",
                    f"Línea {i + 1}: Cule chicharrón, '{variable}' no ta' declarada",
                    f"Línea {i + 1}: Barro hermano, '{variable}' no ta' en el combo",
                    f"Línea {i + 1}: Ey cuadro, '{variable}' ta' más perdida",
                    f"Línea {i + 1}: Apué, '{variable}' es un bochorno sin declarar"
                ]
                array_error.append(random.choice(mensajes_op_no_existe))
            try:
                sympy.sympify(operacion)
            except (ValueError, SyntaxError):
                mensajes_op_mal = [
                    f"Línea {i + 1}: Cule chicharrón, esa operación ta' más arrebatao que cara e' queso",
                    f"Línea {i + 1}: La operación ta' más corroncho que coleto en carnaval",
                    f"Línea {i + 1}: Barro esa operación, ta' más chambón que abanico sin luz",
                    f"Línea {i + 1}: Aja cuadro, esa operación ta' achicopalao total",
                    f"Línea {i + 1}: Apué, la operación ta' más arrayúo que bollón en playa"
                ]
                array_error.append(random.choice(mensajes_op_mal))

        # función Mensaje.Texto
        elif re.match(r'^Mensaje\.Texto\(([^)]+)\);$', linea):
            mensaje = re.search(r'^Mensaje\.Texto\(([^)]+)\);$', linea).group(1)
            if mensaje.startswith('"') and mensaje.endswith('"'):
                mensaje = mensaje[1:-1]
            else:
                if mensaje not in variables_declaradas:
                    mensajes_mensaje_error = [
                        f"Línea {i + 1}: Barro, '{mensaje}' no ta' en el combo cuadro",
                        f"Línea {i + 1}: Aja calidad, '{mensaje}' es pura carreta",
                        f"Línea {i + 1}: Cule problema, '{mensaje}' no existe hermano",
                        f"Línea {i + 1}: Apué, '{mensaje}' ta' más perdida que chancleta",
                        f"Línea {i + 1}: Ey cuadro, '{mensaje}' es un chicharrón sin declarar"
                    ]
                    array_error.append(random.choice(mensajes_mensaje_error))

        else:
            mensajes_sintaxis = [
                f"Línea {i + 1}: Achicopalao, eso ta' más corroncho, no parece código bacano",
                f"Línea {i + 1}: Cule vaina, esa sintaxis ta' más chambón que coleto",
                f"Línea {i + 1}: Barro hermano, eso no es código chévere",
                f"Línea {i + 1}: Aja cuadro, eso ta' más arrayúo que la algarabía",
                f"Línea {i + 1}: Apué, esa línea ta' más arrebatao que chapeto en carnaval"
            ]
            array_error.append(random.choice(mensajes_sintaxis))

    if not array_error:
        mensajes_exito = [
            # Grupo 1 - Elegantes
            [
                "Aja, cule código bacano! Ta' más cachetoso que domingo de playa",
                "Chévere cuadro! Compiló sin chicharrones, ta' más avispado que vendedor con billullo",
                "No te la cagaste! El código ta' más arrestao que man en carnaval"
            ],
            # Grupo 2 - Calidad
            [
                "Ey calidad! Tu código ta' más chévere que boli en verano",
                "Dale cuadro! Sin errores, más bacano que chancletas nuevas",
                "Apué! El código ta' limpio como playa en domingo"
            ],
            # Grupo 3 - Chistosos
            [
                "Añoñí que ta' bacano! Ni un chicharrón en el combo",
                "Cule código hermano! Ta' más avispado que calilla con billullo",
                "Ajá cuadro! Compiló más rápido que coleto corriendo del chance"
            ],
            # Grupo 4 - Barranquilla
            [
                "Ta' chévere hermano! Más cachetoso que cachucha nueva",
                "Ey cuadro! El código ta' más arrestao que man con billullo",
                "Qué bacano! Sin errores como día sin bochorno"
            ],
            # Grupo 5 - Creativos
            [
                "Dale que vamos! El código ta' más limpio que chancleta sin barro",
                "Apué cuadro! Compiló sin carreta, todo chévere",
                "Cule código! Ta' más avispado que vendedor de boli"
            ]
        ]
        
        grupo_elegido = random.choice(mensajes_exito)
        consola.config(state="normal")
        consola.delete("1.0", "end")
        for mensaje in grupo_elegido:
            consola.insert("end", mensaje + "\n")
        consola.config(state="disabled")
    else:
        encabezados_error = [
            "Ey cuadro! Te pillé una carrandanga de errores:",
            "Aja hermano! Hay varios chicharrones que resolver:",
            "Apué! Te encontré estos problemas en el código:",
            "Barro cuadro! Mira los errores que salieron:",
            "Cule problema! Revisa estos chicharrones:"
        ]
        
        finales_error = [
            "Apué! Ponte avispado y no seas chambón, arregla esa vaina!",
            "Dale cuadro! Cuadra ese código que ta' más corroncho",
            "Ey calidad! Arregla esos chicharrones y dale otra vez",
            "Aja hermano! No te aguacates y dale con más camello",
            "Añoñí que tienes que arreglar esa carreta cuadro!"
        ]
        
        consola.config(state="normal")
        consola.delete("1.0", "end")
        consola.insert("end", random.choice(encabezados_error) + "\n\n")
        for error in array_error:
            consola.insert("end", error + "\n")
        consola.insert("end", "\n" + random.choice(finales_error) + "\n")
        consola.config(state="disabled")

def FnLimpiar():
    input_editor.delete("1.0", "end")
    consola.config(state="normal")
    consola.delete("1.0", "end")
    
    mensajes_limpiar = [
        "Aja! Todo limpio como chancletas nuevas, dale que vamos otra vez cuadro!",
        "Apué! Más limpio que playa sin algarabía, dale hermano!",
        "Chévere! Ta' todo nuevo como cachucha sin barro",
        "Dale cuadro! Limpio como boli recién hecho",
        "Ey calidad! Todo bacano pa' empezar de nuevo"
    ]
    
    consola.insert("end", random.choice(mensajes_limpiar) + "\n")
    consola.config(state="disabled")

# Configurar la ventana principal
ventana = tk.Tk()
ventana.attributes("-fullscreen", True)
ventana.title("Compilador Costeñol - Barranquilla La Arenosa")

def FnCerrar():
    if ventana.winfo_exists():
        consola.config(state="normal")
        consola.delete("1.0", "end")
        
        mensajes_despedida = [
            "Nos vemos cuadro! Que te vaya bacano, aja!",
            "Me abro hermano! Que estés chévere",
            "Dale que nos pillamos después cuadro!",
            "Ey calidad! Hasta la próxima hermano",
            "Apué! Nos vemos, que te vaya bacano!"
        ]
        
        consola.insert("end", random.choice(mensajes_despedida) + "\n")
        consola.config(state="disabled")
        ventana.after(1000, ventana.destroy)

# Colores costeños
color_fondo = "#87CEEB"  # Azul cielo
color_arena = "#F4E4C1"  # Color arena
color_texto = "#000000"
fuente_codigo = ("Courier New", 12)
fuente_titulo = ("Arial Black", 14)

ventana.configure(bg=color_fondo)

# Título
titulo = tk.Label(ventana, text="COMPILADOR COSTEÑOL - PA' LA GENTE BACANA", 
                  bg=color_fondo, fg="#FF6B6B", font=fuente_titulo)
titulo.place(relx=0.5, rely=0.02, anchor="center")

# Etiqueta editor
label_editor = tk.Label(ventana, text="Mete tu código aquí cuadro:", 
                       bg=color_fondo, fg=color_texto, font=("Arial", 11, "bold"))
label_editor.place(relx=0.05, rely=0.045)

input_editor = tk.Text(ventana, height=20, width=50, bg="#FFFFFF", fg=color_texto, 
                      font=fuente_codigo, insertbackground="#FF6B6B", relief="solid", bd=2)

# Etiqueta consola
label_consola = tk.Label(ventana, text="Aquí sale la vuelta:", 
                        bg=color_fondo, fg=color_texto, font=("Arial", 11, "bold"))
label_consola.place(relx=0.05, rely=0.475)

consola = tk.Text(ventana, state="disabled", height=10, width=50, bg="#1a1a1a", 
                 fg="#00FF00", font=fuente_codigo, relief="solid", bd=2)

# Posicionamiento
input_editor.place(relx=0.05, rely=0.08, relwidth=0.9, relheight=0.37)  
consola.place(relx=0.05, rely=0.51, relwidth=0.9, relheight=0.25)  

# Espacio botones
espacio_botones = tk.Frame(ventana, bg=color_arena, relief="raised", bd=3)
espacio_botones.place(relx=0.05, rely=0.78, relwidth=0.9, relheight=0.18)

label_botones = tk.Label(espacio_botones, text="DALE A LOS BOTONES", 
                        bg=color_arena, fg="#4B0082", font=("Arial", 10, "bold"))
label_botones.place(relx=0.5, rely=0.15, anchor="center")

# Botón compilar
boton_validar = tk.Button(espacio_botones, text="Dale Compilar!", command=FnValidar,
                         cursor="hand2", relief="raised", bd=3)
boton_validar.place(relx=0.08, rely=0.35, relwidth=0.22, relheight=0.45)
boton_validar.config(bg="#FFD700", fg="black", font=("Arial", 11, "bold"),
                    activebackground="#FFA500", activeforeground="white")

# Botón limpiar
boton_limpiar = tk.Button(espacio_botones, text="Limpiar Vaina", command=FnLimpiar,
                         cursor="hand2", relief="raised", bd=3)
boton_limpiar.place(relx=0.39, rely=0.35, relwidth=0.22, relheight=0.45)
boton_limpiar.config(bg="#FF6B6B", fg="white", font=("Arial", 11, "bold"),
                    activebackground="#FF1493", activeforeground="white")

# Botón cerrar
boton_cerrar = tk.Button(espacio_botones, text="Abrirse", command=FnCerrar,
                        cursor="hand2", relief="raised", bd=3)
boton_cerrar.place(relx=0.70, rely=0.35, relwidth=0.22, relheight=0.45)
boton_cerrar.config(bg="#4B0082", fg="white", font=("Arial", 11, "bold"),
                   activebackground="#8B008B", activeforeground="white")

# Mensaje inicial
mensajes_bienvenida = [
    ["Aja cuadro! Bienvenido al Compilador Costeñol",
     "Dale que aquí validamos código más bacano que sancocho",
     "No seas chambón y sigue la sintaxis, añoñí?",
     "Recuerda: Variables en minúscula y todo con punto y coma"],
    
    ["Ey calidad! Este es el Compilador Costeñol",
     "Aquí compilamos más chévere que vendedor de boli",
     "Ponte avispado con la sintaxis cuadro",
     "Variables con minúscula y no olvides el punto y coma"],
    
    ["Apué hermano! Compilador Costeñol listo",
     "Dale que revisamos código sin chicharrones",
     "No te la cagues con la sintaxis",
     "Todo en minúscula y con punto y coma al final"]
]

grupo_bienvenida = random.choice(mensajes_bienvenida)
consola.config(state="normal")
for mensaje in grupo_bienvenida:
    consola.insert("end", mensaje + "\n")
consola.config(state="disabled")

ventana.mainloop()