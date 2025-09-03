PARA EJECUTAR EL PROYECTO Y REALIZAR PRUEBAS

1.- INSTALAR UN ENTORNO VIRTUAL
"python -m venv tutorial-env"

2.- EJECUTAR EL ENTORNO VIRTUAL 
"tutorial-env\Scripts\activate"

#El nombre del entorno VIRTUAL lo pueden modificar a su gusto 
python -m venv "nombre del entorno deseado"
"nombre del entorno deseado"\Scripts\activate

3.- INSTALAR LAS LIBRERIAS PARA QUE EL PROYECTO FUNCIONE "requirements.txt"
"pip install -r requirements.txt"

4.- EJECUTAR EL ARCHIVO "run.py" ES PARA INICIAR EL PROYECTO 

#En el archivo ".env" estan las configuraciones para modificar las rutas
como en endpoint , la ip deseada, el puerto donde estaria alojado 
el proyecto asi como las extensiones para que el algoritmo lea el archivo

EN EL POSTMAN EJECUTAR UN body "form-data" de nombre "file" bajo la ip http://localhost:5000/upload
mandando un "POST" esto para asi tener el endpoint y pasar la api al N8N , ya solo quedaria que
ejecuten una llamada de api a OPENAI para que el resultado lo analice y lo acomode en otro json 
para que lo puedan procesar y pasar al excel o csv 

