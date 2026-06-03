¿Por qué no es viable utilizar una arquitectura síncrona HTTP REST
para interconectar 10000 sensores industriales que reportan datos cada 100 milisegundos?

  Esa frecuencia nos generaría unas 100000 peticiones por segundo y como HTTP abre un
  hilo por cada petición hace que la RAM se agote y el procesador se congele por 
  un exceso de tareas simultáneas (colapso del servidor). Además, como las cabeceras de texto HTTP pesan unos
  500 bytes y que se usan para enviar datos datos telemétricos de temperatura que 
  solo pesan 15 bytes pues se evidenciaría un desperdicio de ancho de banda ya que la
  mayoría de información es peso muerto. Por el cpntrario MQTT mantiene una sola
  conexión y su cabecera pesa 2 bytes.

Explique en qué escenarios de desarrollo de software es imperativo
utilizar el nivel QoS 2 en lugar de QoS 0.

  En controles de emergencia industriales, ya que QoS2 nos asegura que el mensaje llegue
  exactamente una vez (no se pierde y tampoco se repite) así evitamos que una orden de
  apagar una máquina se pierda o se duplicque por mala señal lo que puede romper el equipo
  o causar accidentes en el peor de los casos. 
  También sistemas de cobros y almacenes porque en peajes automáticos o descuentos de 
  stock de inventario, si el mensaje se duplica por un reintento de red, se le cobraría
  el doble al usuario o se descuadrarían las cuentas.

El uso ineficiente de protocolos de red aumenta el procesamiento
en centros de datos, incrementando la huella de carbono. ¿Cómo contribuye el diseño de
protocolos eficientes como MQTT a la sostenibilidad tecnológica de las regiones rurales
del Perú?

  Extiende la vida de los equipos. Como MQTT envía paquetes muy pequeños, el modem
  sensor transmite en milisegundos y se apaga de inmediato lo cual evita cambiar baterías
  seguido reduciendo así la basura electrónica y mejor si usan paneles solares.
  Trabaja sin problemas en zonas con cobertura precaria (2G o 3G) o internet satelital caro
  y sin saturar la red, esto es especialmente importante en aquellas zonas rurales donde la 
  conectividad suele ser limitada.
  Contribuye a un ahorro de energía de maner global, ya que al solo transmitir información 
  necesaria disminuimos la carga de datos y le damos menos trabajo de procesamiento a los
  servidores centrales, los cuales utilizan menos electricidad de los centros de datos.
  
