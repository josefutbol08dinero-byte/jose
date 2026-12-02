#!/bin/bash
cd /home/user/jose/video
for id in $(ls proyectos | grep -E '^[0-9]{2}_'); do
  [ -f out/$id.mp4 ] && continue
  film/run_project.sh $id
done
echo TODOS_LISTOS
