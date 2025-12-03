kullanıcılar = {}
sonuc=""

while True:
    sorgu = input("hesaba sahip misin (evet, hayır,çık)     ")
    if sorgu == "evet":
        ad = input("lütfen kullanıcı adını gir: ")
        şifre = input("lütfen şifreni gir: ")

        if ad in kullanıcılar and kullanıcılar[ad] == şifre:
           print("hoş geldin")
           sonuc="hoş geldin"
        else:
            print("tekrar deneyiniz")

    else:
        if sorgu == "hayır":
            a = input("yeni kullanıcı adı: ")        
            ş = input("yeni şifre: ")
            if a in kullanıcılar and kullanıcılar[a] == ş:
                print("hoş geldin ")
            else:
                kullanıcılar[a] = ş
                print("hesap oluşturuldu")
         
    if sorgu=="çık":
        break 
     
    
    if sonuc=="hoş geldin":
           break
    
    
    
    
    