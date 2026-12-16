# İki Kaplumbağa Launch ve Parametre Düğümü (launch_py)

Bu proje, ROS 2 ortamında `kt1` ve `kt2` isim alanlarında iki ayrı `turtlesim` simülasyonunu ve parametreli `daire_param` düğümlerini tek bir launch dosyasıyla başlatarak kaplumbağaların daire çizmesini sağlar.

## Özellikler

- `iki_kaplumbaga.launch.py` ile iki ayrı namespace (`kt1` ve `kt2`) altında `turtlesim_node` ve `daire_param` düğümleri başlatılır.
- `daire_param` düğümü `hiz` ve `yaricap` parametrelerine göre `Twist` komutları yayınlar (Publisher).
- Parametreler launch argümanları ve/veya `config/kaplumbagalar.yaml` dosyası üzerinden ayarlanabilir.

## Kurulum ve Çalıştırma Adımları

### 1. Çalışma Alanını Derleme
```bash
cd ~/ros2_ws
colcon build --packages-select launch_py --symlink-install
source install/setup.bash
```

### 2. Launch Dosyasını Çalıştırma
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.2 hiz2:=2.4
```

### 3. Düğüm ve Konu Grafiğini İnceleme (2. Terminal)
```bash
source ~/ros2_ws/install/setup.bash
rqt_graph
```

### Ekran Görüntüsü
<img width="1920" height="1080" alt="EKRAN" src="https://github.com/user-attachments/assets/d78ab401-8cc4-4407-9a3a-8221271e48fd" />
