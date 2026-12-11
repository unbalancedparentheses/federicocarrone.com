+++
title = "Trabajo"
template = "page.html"
description = "En qué trabajé el último año, día por día, según GitHub."

[extra]
source_hash = "49fb0ae9b442c994"
meta_description = "El último año de trabajo de Federico Carrone en GitHub: un calendario de actividad día por día y los proyectos públicos detrás."
+++

Cada cuadrado es un día. Cuanto más oscuro, más commits, pull requests y revisiones hice en GitHub ese día. Los repositorios privados cuentan en el calendario pero no aparecen con nombre. La tabla muestra los proyectos públicos con más commits, y las barras los muestran semana por semana, así se ve cuándo empezó cada proyecto, cuándo se llevó todo el tiempo y cuándo lo dejé.

{{ worklog() }}

La página se actualiza todos los días con los datos públicos del perfil de GitHub. Casi todo este trabajo lo hago con agentes de IA, que hacen commits en ráfagas, así que pasados los diez commits en un día el cuadrado no se oscurece más.
