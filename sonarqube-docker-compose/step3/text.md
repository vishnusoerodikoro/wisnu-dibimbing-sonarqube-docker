## Step 3: Quality Gate & Cleanup

### 1. Cek status Quality Gate

Di halaman project **Sample Project** di SonarQube, lihat badge besar di bagian atas: **Passed** (hijau) atau **Failed** (merah). Ini yang biasanya dipakai sebagai **gate** untuk block/allow merge di pipeline CI/CD.

Default Quality Gate ("Sonar way") mengecek pada **New Code**:
- Coverage baru minimal 80%
- Duplicated lines baru maksimal 3%
- Tidak boleh ada Bugs, Vulnerabilities, atau Security Hotspot yang belum direview pada kode baru

### 2. Coba lihat detail salah satu issue

Klik salah satu issue (misalnya hardcoded password) untuk melihat:
- **Why is this an issue?** — penjelasan kenapa itu masalah
- Severity & Type (Bug / Vulnerability / Code Smell)
- Rule yang dipakai

### 3. (Opsional) Set custom Quality Gate

Kamu bisa bikin Quality Gate sendiri: **Quality Gates** menu → **Create** → tambahkan kondisi custom sesuai standar tim, misalnya "0 Blocker issues on overall code".

### 4. Cleanup environment

Kalau sudah selesai eksplorasi, matikan semua container:

```
cd ~/sonarqube-lab && docker compose down -v{{exec}}
```

Ini akan menghapus container beserta volume data-nya.

Selesai! Lanjut ke halaman finish untuk ringkasan.
