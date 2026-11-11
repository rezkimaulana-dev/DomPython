import modules.aturan as aturan

peserta=["player","CPU1","CPU2"]
bagian = {}
dek = []
print(aturan.buat_dek(dek))
print("tes acak")
print(aturan.acak_dek(dek))
print(len(dek))
print(aturan.bagi_kartu(peserta,dek,bagian))
print("tes cek kartu")
tanggan = {"tangan": bagian}
print(aturan.cek_kartu((3,5),5,4))
print(aturan.cek_kartu((3,5),5,5))
print(aturan.cek_kartu((3,5),1,1))
print("tes bisa jalan")
print(aturan.bisa_jalan(tanggan["tangan"]["player"],4,5))
print(aturan.bisa_jalan(tanggan["tangan"]["player"],None,None))
print(aturan.bisa_jalan(tanggan["tangan"]["player"],9,9))
print("test taruh papam")
print(aturan.taruh_papan((4,5),6,5))
print(aturan.taruh_papan((4,5),4,1))
print(aturan.taruh_papan((4,5),5,4))
print()
print("tes giliran selanjutnya")
print(aturan.giliran_selanjutnya("player",peserta))
print(aturan.giliran_selanjutnya("CPU1",peserta))
print(aturan.giliran_selanjutnya("CPU2",peserta))
print("tes tangan kosong")
tanggan["tangan"]["CPU1"].clear()
print(aturan.cek_tangan_kosong(tanggan["tangan"],peserta))