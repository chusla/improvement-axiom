cd "$(dirname "$0")"
rm -f DONE
python gx.py play 44 base,v20 > play1.log 2>&1
python gx.py play 44 base,v20 >> play1.log 2>&1
python gx.py pair 44 v20:base > pair1.log 2>&1
python gx.py play 44 home,conduct,away > play2.log 2>&1
python gx.py play 44 home,conduct,away >> play2.log 2>&1
python gx.py pair 44 home:base,conduct:base,away:base,v20:home,v20:conduct,v20:away > pair2.log 2>&1
python gx.py pair 44 v20:base,home:base,conduct:base,away:base,v20:home,v20:conduct,v20:away >> pair2.log 2>&1
date > DONE
