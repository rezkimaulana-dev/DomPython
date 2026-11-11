import modules.aturan as aturan

peserta=["player","CPU1","CPU2"]
bagian = {}
dek = []
print(aturan.buat_dek(dek))
print()
print(aturan.acak_dek(dek))
print(len(dek))
print(aturan.bagi_kartu(peserta,dek,bagian))
print()
print(aturan.cek_kartu((3,5),5,4))
print(aturan.cek_kartu((3,5),5,5))
print(aturan.cek_kartu((3,5),1,1))