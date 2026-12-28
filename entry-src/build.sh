# Rebuild every entry file from source. Usage: zsh build.sh
set -e
D=${0:a:h}; C=${D:h}
cd $D/canvas; python3 print.py
cd $D; python3 elec_work/sch.py; python3 elec_work/data.py; python3 riskwork/gen.py
(cd $C/cad; ../.venv/bin/python partslist.py; ../.venv/bin/python drawings.py; ../.venv/bin/python check_workbooks.py; cp out/drawings.pdf $D/entry/)
zsh elec_work/build.sh; cd $D/entry; python3 $C/entry_pdf.py . concept:6 conops:2 physical:1 risk:1
