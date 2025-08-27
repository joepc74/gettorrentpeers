# gettorrentpeers

Este proyecto permite extraer y mostrar las direcciones IP de los peers de uno o varios archivos `.torrent` utilizando una interfaz gráfica mínima para seleccionar los archivos.

## Requisitos

- Python 3.10 o superior
- Paquetes listados en `requirements.txt`

## Instalación

1. Clona o descarga este repositorio.
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. Ejecuta el script principal:
   ```bash
   python gettorrentpeers.py
   ```
2. Selecciona uno o varios archivos `.torrent` en el diálogo que aparece.
3. El script mostrará en consola las IPs de los peers encontrados para cada archivo.

## Archivos principales

- `gettorrentpeers.py`: Script principal para seleccionar torrents y obtener peers.
- `torrent.py`, `tracker.py`, `peer.py`, `peers_manager.py`, `rarest_piece.py`, `message.py`: Módulos de soporte para el manejo de torrents y trackers.

## Notas

- No se descargan archivos, solo se obtienen los peers de los trackers.
- El script no modifica los archivos `.torrent` ni crea archivos en disco.

## Licencia

MIT
