# Session Memory — 2026-05-06

## Muc tieu session
- Chuyen huong lam viec theo `seomachine` cho project `huonglieutramhuong.com.vn`.
- Chuan hoa context de chay pipeline `/research -> /write -> /optimize` on dinh.
- Tao san topic + plan + brief de chay thu theo thu tu uu tien.
- Setup moi truong Python de test cac script trong `seomachine`.

---

## Viec da hoan thanh

### 1) Chuan hoa context trong `seomachine/context/`
- Da cap nhat:
  - `writing-examples.md` (them 4 bai mau theo giong B2B Trầm Hương)
  - `style-guide.md` (bo template Castos, doi sang style guide dung nganh)
  - `competitor-analysis.md` (khung doi thu cho nganh huong lieu, co TBD cho URL doi thu)

- Da xac nhan cac file context quan trong khac:
  - `brand-voice.md`
  - `features.md`
  - `target-keywords.md`
  - `internal-link-map-target-keyword.md`
  - `seo-guidelines.md`

### 2) Tao topic + thu tu chay
- Da tao topic files:
  - `topics/001-mua-huong-lieu-thuc-pham-tai-tphcm.md`
  - `topics/002-bao-gia-huong-lieu-thuc-pham-nhap-khau.md`
  - `topics/003-huong-dua-bot-san-xuat-banh-keo.md`
  - `topics/004-coa-cq-huong-lieu-thuc-pham.md`
  - `topics/005-fat-powder-cho-kem-va-sua.md`

- Da tao file thu tu chay:
  - `topics/000-topic-run-order.md`

### 3) Tao ke hoach trien khai theo phase
- Da tao:
  - `SEOMACHINE-EXECUTION-PLAN.md`

### 4) Tao output sua nhanh theo audit
- Da tao:
  - `output/homepage-core-copy-rewrite-2026-05-06.md`
  - `output/category-intro-huong-ngot-rewrite-2026-05-06.md`

### 5) Tao san 5 brief trong `seomachine/research/`
- `research/brief-001-mua-huong-lieu-thuc-pham-tai-tphcm.md`
- `research/brief-002-bao-gia-huong-lieu-thuc-pham-nhap-khau.md`
- `research/brief-003-coa-cq-huong-lieu-thuc-pham.md`
- `research/brief-004-huong-dua-bot-san-xuat-banh-keo.md`
- `research/brief-005-fat-powder-cho-kem-va-sua.md`

### 6) Setup moi truong Python
- Da tao `venv` tai: `seomachine/venv`
- Da tao `requirements.txt` tai root `seomachine`:
  - `-r data_sources/requirements.txt`
  - `pytest`
  - `pytest-cov`
- Da cai dependencies thanh cong va test import core libs OK.

---

## Thu tu chay tiep (recommended)
1. `/research mua hương liệu thực phẩm tại TPHCM`
2. `/write mua hương liệu thực phẩm tại TPHCM`
3. `/research báo giá hương liệu thực phẩm nhập khẩu`
4. `/write báo giá hương liệu thực phẩm nhập khẩu`
5. `/research COA hương liệu thực phẩm`
6. `/write COA hương liệu thực phẩm`
7. `/research hương dừa bột dùng trong sản xuất bánh kẹo`
8. `/write hương dừa bột dùng trong sản xuất bánh kẹo`
9. `/research phụ gia thực phẩm fat powder`
10. `/write phụ gia thực phẩm fat powder`

Sau moi bai: chay `/optimize` va sua muc High/Critical truoc khi publish.

---

## Inputs con thieu de nang cap chat luong
- Danh sach 5 doi thu truc tiep (URL) de dien day du `context/competitor-analysis.md`.
- Data tu GSC/GA4/DataForSEO (neu co) de uu tien theo hieu suat that.

