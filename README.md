# EsSENDtial website

Static website for **EsSENDtial Alternative Provision** (Essendtial Ltd, company 16502225).
Plain HTML, CSS and a few lines of JavaScript. No build step, no cookies, no tracking, no third-party scripts.

## Editing pages
All page content lives in `build.py`. Edit the text there, then run:

```
python3 build.py
```

This regenerates every `.html` file and `sitemap.xml`. Commit and push: Vercel redeploys automatically.

## Structure
| Path | What it is |
|---|---|
| `*.html` | Generated pages (Home, About, What we offer, Referrals, Families, Safeguarding, Careers, Contact, Policies, Complaints, Privacy, Accessibility, 404) |
| `assets/css/site.css` | All styles (brand tokens at the top) |
| `assets/fonts/` | Self-hosted Poppins and Atkinson Hyperlegible (SIL Open Font Licence) |
| `assets/img/` | Logos, icons, social sharing image |
| `assets/docs/` | Published policies, privacy notices, referral form, safeguarding poster |
| `vercel.json` | Clean URLs and security headers |

## Before going live
- Replace the policy PDFs in `assets/docs/` with the signed, approved versions.
- Confirm `hello@essendtial.co.uk` exists (it is used as the general contact address).
- Connect the domain `essendtial.co.uk` in Vercel (Project → Settings → Domains).
