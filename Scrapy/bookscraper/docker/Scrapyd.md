# Scrapy Layihəsini Scrapyd və ScrapydWeb-ə Deploy Etmək

Bu sənəd `bookscraper` Scrapy layihəsini Docker vasitəsilə Scrapyd və
ScrapydWeb-ə necə yerləşdirmək (deploy etmək), işə salmaq və planlaşdırmaq
barədə addım-addım təlimatdır.

---

## 1. Ümumi Baxış

Sistem iki hissədən ibarətdir:

- **Scrapyd** — spider-ləri işə salan server (port `6800`).
- **ScrapydWeb** — brauzerdə idarəetmə paneli (port `5000`).

Hər ikisi Docker konteynerlərində işləyir. 

- Scrapyd → Python 3.10
- ScrapydWeb → Python 3.10

---

## 2. İlkin Tələblər

Başlamazdan əvvəl bunlar quraşdırılmış olmalıdır:

- **Docker Desktop** (işə salınmış vəziyyətdə olmalıdır)
- **Python** və virtual mühit (`.venv`)
- **scrapyd-client** paketi:

```
uv pip install scrapyd-client
```

Docker-in işlədiyini yoxlamaq üçün:

```
docker --version
```

---

## 3. Docker Konteynerlərini İşə Salmaq

`docker` qovluğuna keçin və konteynerləri qurun:

```
cd docker
docker compose up -d --build
```

İlk dəfə qurulma bir neçə dəqiqə çəkə bilər (image-lər yüklənir və
paketlər quraşdırılır).

Konteynerlərin işlədiyini yoxlayın:

```
docker compose ps
```

Hər ikisi (`scrapyd` və `scrapydweb`) "Up" statusunda olmalıdır.

Bundan sonra bunları brauzerdə aça bilərsiniz:

- **İdarəetmə paneli:** http://localhost:5000
  (giriş: `admin` / `changeme`)
- **Scrapyd API:** http://localhost:6800

---

## 4. `scrapy.cfg` Faylını Yoxlamaq

Layihənin kök qovluğundakı (yəni `scrapy.cfg` faylının olduğu yer)
`scrapy.cfg` faylında deploy hissəsi belə olmalıdır:

```
[settings]
default = bookscraper.settings

[deploy]
url = http://localhost:6800/
project = bookscraper
```

**Qeyd:** `url` `localhost:6800` olmalıdır, çünki host maşınından
Docker bu portu localhost-a yönləndirir.

---

## 5. Layihəni Deploy Etmək

Layihənin kök qovluğunda (harada ki `scrapy.cfg` var) bu əmri işlədin:

```
scrapyd-deploy
```

Uğurlu olduqda belə cavab görəcəksiniz:

```
Server response (200):
{"project": "bookscraper", "version": "...", "spiders": 1, "status": "ok"}
```

`"status": "ok"` o deməkdir ki, layihəniz artıq Scrapyd serverinə
yükləndi.

---

## 6. Spider-i İşə Salmaq (Bir Dəfəlik)

1. Brauzerdə http://localhost:5000 açın və daxil olun.
2. Sol menyudan **Run Spider** seçin.
3. Açılan pəncərədə seçin:
   - **project** → `bookscraper`
   - **_version** → deploy zamanı yaranan versiya nömrəsi
   - **spider** → `toscrapeBooks`
4. **settings & arguments** və **timer task** açarlarını **söndürülü** saxlayın.
5. İstəsəniz **Check CMD** düyməsi ilə əmri əvvəlcədən görün.
6. İşə salma düyməsini basın.

Bundan sonra **Jobs** səhifəsində işin gedişatını (Pending → Running →
Finished) və log-ları izləyə bilərsiniz.

---

## 7. Spider-i Planlaşdırmaq (Timer Task)

Spider-in avtomatik olaraq müəyyən vaxtda işləməsi üçün:

1. **Run Spider** səhifəsində **timer task** açarını **açın**.
2. Sahələri doldurun (cron formatı):
   - **name** — tapşırığın adı, məsələn `gunluk_kitab_yigimi`
   - **minute** — dəqiqə (0–59)
   - **hour** — saat (0–23)
   - **day** — ayın günü (`*` = hər gün)
   - **day_of_week** — həftənin günü (`*` = hər gün)

**Nümunə — hər gün gecə saat 02:00-da:**

```
name: gunluk_kitab
minute: 0
hour: 2
day: *
day_of_week: *
```

**Vacib qeydlər:**

- `*` "hər" deməkdir. Konkret dəyər istədiyiniz yerə rəqəm yazın.
- **minute** sahəsini həmişə konkret rəqəm edin. Əks halda (`*` qalsa)
  spider həmin saatda hər dəqiqə işləyər (60 dəfə).
- **Saat qurşağı:** planlaşdırıcı konteynerin saatından (adətən UTC)
  istifadə edir, sizin yerli Azərbaycan saatınızdan yox. Buna görə
  saatı təyin edərkən fərqi nəzərə alın (UTC+4 → yerli saatdan 4 saat çıxın).
- Timer task yalnız Docker konteynerləri işlədiyi zaman fəaliyyət göstərir.
  Kompüter söndürülübsə və ya Docker bağlıdırsa, planlaşdırılmış işlər
  ötürülür (missed olur).

---

## 8. Faydalı Docker Əmrləri

Konteynerlərin statusunu görmək:

```
docker compose ps
```

Log-lara baxmaq:

```
docker compose logs scrapyd
docker compose logs scrapydweb
```

Konteynerləri dayandırmaq:

```
docker compose down
```

Konteynerləri yenidən qurmaq (dəyişiklikdən sonra):

```
docker compose build --no-cache
docker compose up -d
```

---

## 9. Vacib Qeydlər (DuckDB və Proxy)

- **Proxy:** `books.toscrape.com` saytı üçün proxy lazım deyil. Deploy
  etməzdən əvvəl `settings.py` faylında `DECODO_PROXY_ENABLED = False`
  olduğundan əmin olun.

- **DuckDB nəticələri:** Spider Scrapyd konteynerinin içində işlədiyi
  üçün `books.duckdb` faylı da konteynerin içində yaranır, sizin host
  qovluğunuzda yox. Nəticələri host maşınına çıxarmaq üçün
  `docker-compose.yml` faylında volume (qovluq bağlantısı) əlavə etmək
  lazımdır.

- **Yeni dəyişikliklər:** Kodda hər dəyişiklikdən sonra layihəni yenidən
  deploy etməlisiniz (`scrapyd-deploy`), yoxsa Scrapyd köhnə versiyanı
  işlədəcək.

---

## 10. Qısa Yaddaş (Cheat Sheet)

| Addım | Əmr |
|-------|-----|
| Konteynerləri qur | `docker compose up -d --build` |
| Status yoxla | `docker compose ps` |
| Layihəni deploy et | `scrapyd-deploy` |
| Panel | http://localhost:5000 |
| Log-lar | `docker compose logs scrapydweb` |
| Dayandır | `docker compose down` |