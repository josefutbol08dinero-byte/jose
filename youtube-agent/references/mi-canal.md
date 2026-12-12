# Modo Mi canal: analítica propia

Objetivo: un diagnóstico claro (qué va bien, qué va mal, por qué) y 3–5 acciones
priorizadas para las próximas semanas.

## Datos
1. `list_my_youtube_channels` → elige el canal (pregunta si hay varios).
2. Panorama: `get_my_channel_overview`, `get_my_channel_analytics` (compara el periodo
   actual con el anterior: por defecto últimos 28 días vs. 28 anteriores).
3. Según la pregunta, añade:
   - Qué videos funcionan: `get_my_top_videos`, `get_my_video_analytics`.
   - De dónde viene la audiencia: `get_my_traffic_sources`, `get_my_playback_locations`.
   - Retención: `get_my_audience_retention` (dónde se van en cada video).
   - Quién mira: `get_my_audience_demographics`, `get_my_geography_report`, `get_my_device_report`.
   - Suscripciones: `get_my_subscriber_status`.
   - Dinero: `get_my_revenue_report`, `get_video_rpm`.
   - Pruebas A/B de miniatura/título: `get_video_ab_tests`.
4. Si el canal no está conectado, explica que debe conectarlo en Nexlev; mientras tanto
   puedes analizar sus datos públicos con `channel_resolver` + `get_channel_analytics`.

## Cómo diagnosticar
- **Pocas impresiones** → problema de tema/demanda o de consistencia de subida.
- **Impresiones altas, CTR bajo** (<3–4 %) → miniatura/título.
- **CTR bueno, retención baja** (caída fuerte en los primeros 30 s) → gancho o promesa
  no cumplida.
- **Buena retención, pocas suscripciones** → falta de identidad de canal o de serie.
- Compara los 3 mejores vs. los 3 peores videos: ¿qué tienen en común?

## Formato de salida
```
## Resumen (3 líneas)
## Métricas clave (tabla: métrica | este periodo | anterior | cambio)
## Lo que funciona
## Lo que no funciona y por qué
## Plan de acción (3–5 acciones, de mayor a menor impacto)
## Próximas 3 ideas de video (basadas en tus mejores videos)
```
Guarda el informe como `informe-canal-<fecha>.md` si es extenso.
