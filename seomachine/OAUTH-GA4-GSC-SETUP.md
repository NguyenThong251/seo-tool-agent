# Huong Dan Setup OAuth Cho GA4 + GSC

Tai lieu nay dung khi Google khong cho phep them service account (`...iam.gserviceaccount.com`) vao GA4/GSC.

## Muc tieu

- Dung tai khoan Google thuong de dang nhap OAuth
- Lay du lieu GA4 + GSC ma khong can cap quyen cho service account
- Luu token local de dung lai cho nhung lan sau

## 1) Tao OAuth Consent Screen

1. Vao [Google Cloud Console](https://console.cloud.google.com/).
2. Chon project ban dang dung cho SEO Machine.
3. Vao `APIs & Services` -> `OAuth consent screen`.
4. Chon `External` (neu khong dung Workspace noi bo).
5. Dien thong tin co ban:
   - App name: `SEO Machine`
   - User support email: email cua ban
   - Developer contact: email cua ban
6. Save.
7. Them scope:
   - `https://www.googleapis.com/auth/analytics.readonly`
   - `https://www.googleapis.com/auth/webmasters.readonly`
8. Them email cua ban vao `Test users`.

## 2) Tao OAuth Client ID

1. Vao `APIs & Services` -> `Credentials`.
2. Click `Create Credentials` -> `OAuth client ID`.
3. Application type: `Desktop app`.
4. Dat ten (vi du: `seo-machine-desktop`).
5. Download JSON.
6. Luu file vao:
   - `seomachine/credentials/oauth-client.json`

## 3) Bat API Can Thiet

Trong `APIs & Services` -> `Library`, bat:

- `Google Analytics Data API`
- `Google Search Console API`

## 4) Kiem Tra Quyen Tai Khoan Google

Ban phai dung chinh email Google se dang nhap OAuth:

- GA4: email nay can co quyen Viewer/Analyst tren property
- GSC: email nay can co quyen Full tren property

Luu y: Day la email Google thuong, KHONG phai email service account.

## 5) Cau Hinh .env

File `.env` da duoc set san auth mode OAuth. Kiem tra cac bien sau:

```env
GOOGLE_AUTH_MODE=oauth
GOOGLE_OAUTH_CLIENT_SECRETS=./credentials/oauth-client.json
GOOGLE_OAUTH_TOKEN_PATH=./credentials/oauth-token.json

GA4_PROPERTY_ID=your_property_id
GSC_SITE_URL=https://huonglieutramhuong.com.vn/
```

Luu y quan trong:

- `GOOGLE_OAUTH_CLIENT_SECRETS`: la file ban tai tu Google Cloud (OAuth Client ID JSON).
- `GOOGLE_OAUTH_TOKEN_PATH`: KHONG tai tu Google. Day la file token local, he thong se tu tao sau lan dang nhap OAuth dau tien.
- Ban co the giu nguyen:
  - `GOOGLE_OAUTH_TOKEN_PATH=./credentials/oauth-token.json`

Neu ban dung Domain property trong Search Console, `GSC_SITE_URL` co the la:

```env
GSC_SITE_URL=sc-domain:huonglieutramhuong.com.vn
```

## 6) Chay Xac Thuc Lan Dau

Khi chay script GA4/GSC lan dau:

1. Se mo trinh duyet de dang nhap Google
2. Ban bam `Allow`
3. He thong tao file token:
   - `seomachine/credentials/oauth-token.json`

Tu lan sau, he thong tu dong dung token nay (khong can login lai).

## 7) Test Nhanh

Chay tu thu muc `seomachine/`:

```bash
python data_sources/modules/google_search_console.py
python data_sources/modules/google_analytics.py
```

Neu thanh cong, ban se thay output du lieu thay vi loi `Permission denied` hoac `cannot add user`.

## 8) Loi Thuong Gap

- `OAuth client secrets file not found`
  - Kiem tra file `credentials/oauth-client.json` da dung ten chua.
- `invalid_grant`
  - Xoa `credentials/oauth-token.json`, chay lai de dang nhap lai.
- `insufficient permissions`
  - Kiem tra email Google dang nhap OAuth da duoc cap quyen tren GA4/GSC chua.
- Khong thay du lieu GSC
  - Kiem tra `GSC_SITE_URL` dung format URL-prefix hay domain property.

## 9) Bao Mat

- Khong commit `oauth-client.json` va `oauth-token.json` len git.
- Neu nghi lo token:
  - Xoa `oauth-token.json`
  - Revoke app trong Google Account -> Security -> Third-party access
  - Dang nhap lai de cap token moi.

