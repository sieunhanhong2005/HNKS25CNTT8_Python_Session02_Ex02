# doan code ko sai nhung sai logic vi thay vi dung and dev lai di dung or 
donor_age = int(input("nhap so tuoi: "))
donor_weight = float(input("Nhap can nang: "))

if donor_age >= 18 and donor_weight >= 50:
    print("DU DIEU KIEN")
elif donor_age < 18 and donor_weight >= 50:
    print("KO DU DIEU KIEN VI CHUA DU TUOI")
else: 
    print("KO DU DIEU KIEN VI CAN NANG KO DU")