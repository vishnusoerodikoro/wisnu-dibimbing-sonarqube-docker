## Step 1: Setup SonarQube dengan Docker Compose

Kita akan menjalankan SonarQube Community Edition + PostgreSQL sebagai database menggunakan Docker Compose.

### 1. Buat file `docker-compose.yml`

File-nya sudah disiapkan, jalankan perintah berikut untuk membuatnya:

```
mkdir -p ~/sonarqube-lab && cd ~/sonarqube-lab{{exec}}
```

Copy isi `docker-compose.yml` berikut ke dalam file (klik tombol copy di kanan atas code block):

```
cat > docker-compose.yml << 'EOF'
version: "3.8"

services:
  sonarqube:
    image: sonarqube:10.5-community
    container_name: sonarqube
    depends_on:
      - db
    environment:
      SONAR_JDBC_URL: jdbc:postgresql://db:5432/sonar
      SONAR_JDBC_USERNAME: sonar
      SONAR_JDBC_PASSWORD: sonar
      # JVM heap limits - biar nggak makan resource berlebihan di environment lab
      SONAR_CE_JAVAOPTS: "-Xmx512m -Xms128m"
      SONAR_WEB_JAVAOPTS: "-Xmx512m -Xms128m"
      SONAR_SEARCH_JAVAOPTS: "-Xmx512m -Xms512m"
    ports:
      - "9000:9000"
    volumes:
      - sonarqube_data:/opt/sonarqube/data
      - sonarqube_extensions:/opt/sonarqube/extensions
      - sonarqube_logs:/opt/sonarqube/logs
    ulimits:
      nofile:
        soft: 65536
        hard: 65536
    cpus: "1.5"
    mem_limit: 2g
    mem_reservation: 1g
    restart: unless-stopped

  db:
    image: postgres:15-alpine
    container_name: sonarqube_db
    environment:
      POSTGRES_USER: sonar
      POSTGRES_PASSWORD: sonar
      POSTGRES_DB: sonar
    volumes:
      - postgresql_data:/var/lib/postgresql/data
    cpus: "0.5"
    mem_limit: 512m
    restart: unless-stopped

volumes:
  sonarqube_data:
  sonarqube_extensions:
  sonarqube_logs:
  postgresql_data:
EOF{{exec}}
```

### 2. Naikkan limit `vm.max_map_count`

SonarQube (via Elasticsearch di dalamnya) butuh `vm.max_map_count` minimal 262144:

```
sudo sysctl -w vm.max_map_count=262144{{exec}}
```

### 3. Jalankan Docker Compose

```
docker compose up -d{{exec}}
```

### 4. Cek status container

```
docker compose ps{{exec}}
```

Tunggu 1-2 menit sampai SonarQube fully started. Cek log-nya:

```
docker compose logs -f sonarqube{{exec}}
```

Tunggu sampai muncul log `SonarQube is operational`, lalu tekan `Ctrl+C` untuk keluar dari log viewer.

Akses SonarQube di tab **SonarQube** pada dashboard (port 9000). Login default: `admin` / `admin` (kamu akan diminta ganti password saat login pertama).
