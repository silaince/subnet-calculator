import ipaddress

print("================================")
print("       SUBNET CALCULATOR")
print("================================")

# Kullanıcıdan bilgileri alma
ip_address = input("IP adresini giriniz: ").strip()
subnet_input = input(
    "Subnet maskesi (255.255.255.0) veya CIDR (24): "
).strip()

# Boş giriş kontrolü
if not ip_address or not subnet_input:
    print("\nHATA: IP adresi ve subnet bilgisi boş bırakılamaz!")

else:
    try:
        # IP adresini doğrulama
        ip = ipaddress.IPv4Address(ip_address)

    except ipaddress.AddressValueError as error:
        print("\nHATA: IP adresi geçersiz!")
        print("Hata nedeni:", error)

    else:
        try:
            # CIDR girişinde baştaki / işaretini temizleme
            subnet_input = subnet_input.lstrip("/")

            # Network nesnesini oluşturma
            network = ipaddress.IPv4Network(
                f"{ip}/{subnet_input}",
                strict=False
            )

        except ValueError as error:
            print("\nHATA: Subnet maskesi veya CIDR değeri geçersiz!")
            print("Hata nedeni:", error)

        else:
            print("\nIP adresi ve subnet bilgisi geçerlidir!")

            # Toplam IP adresi sayısı
            total_addresses = network.num_addresses

            # Kullanılabilir IP hesaplamaları
            if network.prefixlen <= 30:
                usable_hosts = total_addresses - 2

                first_host = network.network_address + 1
                last_host = network.broadcast_address - 1

                broadcast_info = str(network.broadcast_address)

            elif network.prefixlen == 31:
                usable_hosts = 2

                first_host = network.network_address
                last_host = network.broadcast_address

                broadcast_info = "Geleneksel broadcast kullanılmaz"

            else:
                usable_hosts = 1

                first_host = network.network_address
                last_host = network.network_address

                broadcast_info = "Geleneksel broadcast kullanılmaz"

            # Sonuçları ekrana yazdırma
            print("\n========== NETWORK BİLGİLERİ ==========")

            print("IP Address:", ip)
            print("Subnet Mask:", network.netmask)
            print("CIDR: /", network.prefixlen, sep="")

            print("Network Address:", network.network_address)
            print("Broadcast Address:", broadcast_info)

            print("Toplam IP Adresi:", total_addresses)
            print("Kullanılabilir Host Sayısı:", usable_hosts)

            print("İlk Kullanılabilir IP:", first_host)
            print("Son Kullanılabilir IP:", last_host)

            print("=======================================")