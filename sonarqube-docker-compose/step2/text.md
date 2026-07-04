## Step 2: Generate Token & Scan Sample Project

### 1. Generate token di SonarQube

1. Buka SonarQube di tab dashboard, login (`admin` / password baru kamu)
2. Klik avatar di kanan atas → **My Account** → tab **Security**
3. Di bagian **Generate Tokens**, kasih nama misalnya `killercoda-token`, klik **Generate**
4. Copy token yang muncul (hanya ditampilkan sekali!)

Simpan token itu ke variable di terminal (ganti `PASTE_TOKEN_DISINI`):

```
export SONAR_TOKEN=PASTE_TOKEN_DISINI{{exec}}
```

### 2. Siapkan sample project

Buat project sederhana yang sengaja punya beberapa code smell & security issue untuk didemokan:

```
mkdir -p ~/sample-project && cd ~/sample-project{{exec}}
```

```
cat > app.py << 'EOF'
import os
import subprocess

PASSWORD = "admin123"  # hardcoded credential, SonarQube should flag this


def get_user_input():
    return input("Enter command: ")


def run_command(cmd):
    # deliberately unsafe: command injection risk for demo purposes
    result = subprocess.run(cmd, shell=True, capture_output=True)
    return result.stdout


def divide(a, b):
    return a / b  # no zero-check, potential bug


def unused_function():
    x = 1
    y = 2
    z = x + y
    # z is never used -> code smell


class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, name, password):
        self.users.append({"name": name, "password": password})

    def find_user(self, name):
        for u in self.users:
            if u["name"] == name:
                return u
        return None


if __name__ == "__main__":
    cmd = get_user_input()
    output = run_command(cmd)
    print(output)
    print(divide(10, 0))
EOF{{exec}}
```

```
cat > sonar-project.properties << 'EOF'
sonar.projectKey=sample-project
sonar.projectName=Sample Project
sonar.sources=.
sonar.host.url=http://localhost:9000
sonar.python.version=3.10
sonar.sourceEncoding=UTF-8
EOF{{exec}}
```

### 3. Jalankan SonarScanner via Docker

Kita pakai image resmi `sonarsource/sonar-scanner-cli`, jadi tidak perlu install apapun:

```
docker run --rm \
  --network=host \
  -e SONAR_HOST_URL="http://localhost:9000" \
  -e SONAR_TOKEN="$SONAR_TOKEN" \
  -v "$(pwd):/usr/src" \
  sonarsource/sonar-scanner-cli{{exec}}
```

### 4. Lihat hasilnya

Buka tab **SonarQube** → klik project **Sample Project**. Kamu akan lihat:

- Beberapa **Bugs** (contoh: division tanpa zero-check)
- **Vulnerabilities** (hardcoded password, command injection via `shell=True`)
- **Code Smells** (unused variable, dll)
- **Security Hotspots** yang perlu direview manual

### 5. (Opsional) Contoh integrasi GitLab CI

Kalau project ini nantinya ada di GitLab, begini contoh `.gitlab-ci.yml` untuk auto-scan setiap push:

```
cat > .gitlab-ci.yml << 'EOF'
stages:
  - test
  - sonarqube-check

sonarqube-check:
  stage: sonarqube-check
  image:
    name: sonarsource/sonar-scanner-cli:latest
    entrypoint: [""]
  variables:
    SONAR_USER_HOME: "${CI_PROJECT_DIR}/.sonar"
    GIT_DEPTH: "0"
  cache:
    key: "${CI_JOB_NAME}"
    paths:
      - .sonar/cache
  script:
    - sonar-scanner
        -Dsonar.projectKey=sample-project
        -Dsonar.sources=.
        -Dsonar.host.url=${SONAR_HOST_URL}
        -Dsonar.login=${SONAR_TOKEN}
  allow_failure: true
  only:
    - main
    - merge_requests
EOF{{exec}}
```

Di GitLab kamu tinggal set CI/CD variable `SONAR_HOST_URL` dan `SONAR_TOKEN` (masked), lalu pipeline akan otomatis scan tiap push/MR.
