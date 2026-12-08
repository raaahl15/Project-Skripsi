$s=$PSScriptRoot  # generator, refs.json and outputs live next to this script
$cli="C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe"
python -X utf8 "$s\gen_deck.py" "$s\deck_cmds.json" "$s\refs.json"
python -X utf8 -c "import json;c=json.load(open(r'$s\deck_cmds.json',encoding='utf-8'));json.dump([{'command':'command.batch','params':{'commands':c}}],open(r'$s\deck_script.json','w',encoding='utf-8'),ensure_ascii=False)"
$in=$args[0]  # path to the deck .figcraft file
& $cli run "$s\deck_script.json" --in "$in" --out "$s\deck_out.figcraft" 2>&1 | % { "$_" } | Select-Object -Last 1
$o="$s\new_png"
foreach ($n in @("N1 · Latar Belakang","N2 · Rumusan dan Batasan","N3 · Praproses","N4 · Model Klasifikasi","N5 · Data Hasil Ekstraksi","N6 · Model A Rinci","N7 · Model B Rinci","N8 · Model C Rinci","N9 · Perbandingan Algoritma","N10 · Validasi dan Ketahanan","N11 · Keterbatasan","N12 · Saran","19 · Daftar Pustaka")) {
 $fn = ($n -replace '[^A-Za-z0-9]','_') + ".png"
 & $cli export "$s\deck_out.figcraft" --page "05 · Deck Sidang Rahul" --node "$n" --out "$o\$fn" 2>&1 | Out-Null }
python -I "$s\montage.py" "$s\m1.png" "$o\N1___Latar_Belakang.png" "$o\N2___Rumusan_dan_Batasan.png" "$o\N3___Praproses.png" "$o\N4___Model_Klasifikasi.png" "$o\N5___Data_Hasil_Ekstraksi.png" "$o\N6___Model_A_Rinci.png"
python -I "$s\montage.py" "$s\m2.png" "$o\N7___Model_B_Rinci.png" "$o\N8___Model_C_Rinci.png" "$o\N9___Perbandingan_Algoritma.png" "$o\N10___Validasi_dan_Ketahanan.png" "$o\N11___Keterbatasan.png" "$o\N12___Saran.png"

