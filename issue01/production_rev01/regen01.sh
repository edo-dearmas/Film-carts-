set -e -o pipefail
S=/home/claude/cart/production_rev01/tools   # audits and the shop-file hygiene scan (moved here from the session scratchpad)
D=/home/claude/cart/production_rev01
cd /home/claude/cart
python3 -c "import cart_model as cm; cm.export('$D', 'cart')" 2>&1 | tail -1
python3 $D/renders.py | tail -1   # sheet 1 loaded render, from the current model
(cd $S && python3 audit.py > audit_rev01.txt 2>&1; python3 clash_load.py > clash_rev01.txt 2>&1) &
cd $D
python3 tr/merge.py
rm -f es_missing.jsonl
export ES_MODE=apply
python3 flats.py | tail -1
python3 run_sheets.py base_sheet.py frame_sheet.py divider_sheet.py gel_sheet.py pan_sheet.py handles_sheet.py 2>&1 | tail -6
(cd sheets && python3 ../ga_sheet.py | tail -1 && python3 ../cutlist_sheet.py | tail -1 && python3 ../details_sheet.py | tail -1 && python3 ../flats_sheet.py | tail -1)
python3 merge_set.py
python3 $S/pdf_pages_check.py
python3 fab_notes.py
python3 inspection.py
python3 make_xlsx.py
python3 /mnt/skills/public/xlsx/scripts/recalc.py carro_4x4_lista_corte_rev01.xlsx 60 | grep total_errors
python3 /mnt/skills/public/xlsx/scripts/recalc.py carro_4x4_coste_interno_rev01.xlsx 60 | grep total_errors
python3 export_step.py | tail -1
python3 $S/meta_clean.py   # review 03: author and language in the file properties, no tool names
rm -rf shop && mkdir -p shop/dxf
cp carro_4x4_planos_rev01.pdf carro_4x4_notas_fabricacion_rev01.pdf carro_4x4_registro_control_rev01.pdf carro_4x4_lista_corte_rev01.xlsx carro_4x4_rev01.step carro_4x4_dxf_rev01.zip shop/
rm -f shop/dxf -r
rm -f carro_4x4_paquete_produccion_rev01.zip && python3 $S/zip_dated.py   # re-check 12b: entries dated with the issue
echo "missing translations: $(cat es_missing.jsonl 2>/dev/null | wc -l)"
wait
python3 $S/hyg01.py | tail -2
cat $S/audit_rev01.txt | grep overlapping; tail -2 $S/clash_rev01.txt
echo ALLDONE
