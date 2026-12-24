# Eficiencia de tokens

## Reglas
1. **Nunca** leer `MechaCombat.json` completo (~2 MB) ni pegarlo. Extraer con script lo que la tarea toca.
2. Los docs son la memoria: si `04`/`05` responden la pregunta y el JSON no cambió, no reinspeccionar.
3. Primero cabeceras (`# EXTERNO …` y `## GROUP`), después el grupo concreto, por último el evento.
4. Tareas pequeñas: contexto mínimo (1 externo + contratos implicados). Tareas delicadas (daño, spawn, guardado, orden de Links): leer productores y consumidores antes de tocar.
5. Separar investigación → plan → implementación; no repetir la investigación en la implementación.
6. Referenciar docs (`ver 02 §3`) en vez de repetir explicaciones. Respuestas cortas; listas solo si aportan.
7. No auditorías generales para tareas específicas. No informes largos sin uso práctico.
8. Precisión antes que ahorro: si una dependencia no está clara, leerla.

## Comandos (copiar a un directorio de trabajo fuera del proyecto)
Volcado compacto de eventos (no modifica nada):
```python
# dump.py  uso: python3 dump.py MechaCombat.json ext <NombreExterno|*>   |  scene <Escena|*>
import json,sys,os
CL=int(os.environ.get('CL','400'))
p=json.load(open(sys.argv[1],encoding='utf-8'))
def instr(i):
    t=i['type']['value']; inv='NOT ' if i['type'].get('inverted') else ''
    s=inv+t+'('+', '.join(i.get('parameters',[]))+')'
    if i.get('subInstructions'): s+='{'+' | '.join(instr(x) for x in i['subInstructions'])+'}'
    return s
def ev(e,d,out):
    ind='  '*d; t=e.get('type','')
    if e.get('disabled'): out.append(ind+'[DISABLED]')
    if t.endswith('Comment'): out.append(ind+'# '+e.get('comment','').replace('\n',' | ')[:CL]); return
    if t.endswith('Group'): out.append(ind+'## GROUP '+e.get('name',''))
    elif t.endswith('Link'): out.append(ind+'-> LINK '+e.get('target','')); return
    elif t.endswith('JsCode'):
        c=e.get('inlineCode',''); c=''.join(c) if isinstance(c,list) else c
        out.append(ind+'JS: '+c[:1500].replace('\n','⏎')); return
    else:
        h=t.split('::')[-1]
        if 'ForEachChildVariable' in t: h+=' %s k=%s v=%s'%(e.get('iterableVariableName'),e.get('keyIteratorVariableName'),e.get('valueIteratorVariableName'))
        elif 'ForEach' in t: h+=' '+str(e.get('object',''))
        c=' & '.join(instr(i) for i in e.get('conditions',[])) or 'always'
        out.append(ind+'['+h+'] IF '+c+' DO '+' ; '.join(instr(i) for i in e.get('actions',[])))
    for s in e.get('events',[]): ev(s,d+1,out)
src={'scene':[(l['name'],l['events']) for l in p['layouts']],'ext':[(l['name'],l['events']) for l in p['externalEvents']]}[sys.argv[2]]
for n,evs in src:
    if sys.argv[3] in ('*',n):
        out=[]; [ev(e,0,out) for e in evs]; print('===',n); print('\n'.join(out))
```
Atajos:
- Solo cabeceras de todos los sistemas: `python3 dump.py MechaCombat.json ext '*' | grep -E '^===|^ *#|GROUP'`
- Un grupo concreto: `... ext Core_Dano | sed -n '/GROUP 2)/,/GROUP 3)/p'`
- ¿Quién usa X?: `... ext '*' | grep -n 'Temporal.Spawn.Hay'` (o buscar en el JSON con `grep -c`).
- Valor de datos: `python3 -c "import json;p=json.load(open('MechaCombat.json',encoding='utf-8'));print([v for v in p['variables'] if v['name']=='Datos'][0]['children'][0]['name'])"` (mejor: función `plain()` que convierte variables a dict y `json.dumps` del subárbol).
- Recortar líneas largas: `| cut -c1-400`.

## Skills
| Skill | Qué hace realmente | Cuándo | Cuándo no |
|---|---|---|---|
| `gdevelop-expert` | Reglas duras (no inventar APIs, JSON válido ≠ funcional, alcance estricto), modos de trabajo y 14 referencias temáticas etiquetadas [V]/[C]/[?] | Toda tarea técnica de GDevelop; abrir solo la referencia necesaria | Su `astraflare.md` es de otro proyecto: ignorarlo |
| `ponytail` | Cambio mínimo completo, sin abstracciones "para luego"; cerrar con lo no comprobado y riesgos. Niveles lite/full/ultra | Implementación y correcciones (nivel `full`); `ultra` para cuestionar peticiones infladas | Diseño de juego o documentación extensa pedida |
| `caveman` | **Solo cambia el estilo de las respuestas** (frases cortas, palabras simples, máx. 3 viñetas). No lee archivos ni ahorra contexto de entrada | Si el usuario la pide para respuestas rápidas | Documentación, planes, informes de entrega, contratos (pierde precisión); está pensada en inglés |

**Conflictos detectados**
- Caveman "máx. 3 viñetas" vs. informes estructurados de entrega → los informes mandan; caveman solo en charla.
- Ponytail "lo más pequeño" vs. reglas de validación/documentación del proyecto → ponytail no recorta validación ni actualización de docs (su propia regla: no recortar lo que el usuario pidió).
- Ponytail y gdevelop-expert coinciden (alcance estricto, informe de lo no verificado): usar el formato de informe de `WORK_PROTOCOL.md`, que cubre ambos.

**Combinación recomendada:** gdevelop-expert (qué es correcto) + ponytail full (cuánto cambiar) en implementación. Caveman solo a petición.
Ninguna de las tres hace lectura selectiva de archivos: eso lo dan estas reglas y los comandos de arriba.
