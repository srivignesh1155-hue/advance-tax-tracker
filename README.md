# Advance Tax Tracker

Track **tax payments and advance tax** for many Income Tax clients in one place. It reads each client's challans from the Income Tax e-Filing portal and shows them as a dashboard with an advance tax register.

## What it does

- **Fetches challans** (e-Pay Tax > Payment History) for every client, under both the Income-tax Act 1961 and 2025 screens.
- **Advance tax register** for each financial year, in the portal's payment windows: 1st instalment (1 Apr - 15 Jun), 2nd (16 Jun - 15 Sep), 3rd (16 Sep - 15 Dec), 4th (16 Dec - 15 Mar) and final (16 Mar - 31 Mar). Each payment is placed by its payment date. You mark which clients are on the **Advance Tax list**, and clients with nothing paid in a window show **UP** (unpaid).
- **Party-wise and year-wise summaries**: advance tax, self-assessment tax, other tax and total paid, by client and financial year.
- **Client messages**: pick the year and payment, type each client's amount, and copy a ready message to send.
- **Login status** per client: password OK, wrong password, or 2FA / Aadhaar enabled.
- **Excel and PDF downloads** of the challan register, summaries, the advance tax register and the client list.
- **One client master**: add clients by hand or import from Excel (a sample sheet is built in).

## Screens

| Screen | Use |
|---|---|
| Dashboard | Totals and clients needing attention |
| Advance Tax | Instalment-wise register for the chosen financial year |
| Client Messages | Ready-to-send messages with each client's amount |
| 1961 Act / 2025 Act | Every challan under each Act, filterable, with Excel / PDF download |
| Party-wise Summary | Party-wise and year-wise totals |
| Clients & Fetch | Tick clients and fetch from the portal |
| Client master | Names, PANs and passwords; import / export |

## Setup

1. Install **Python 3.10+** and **Google Chrome**.
2. Double-click `Support/Install Requirements.bat` (once). It installs `selenium` and `openpyxl`.
3. Double-click `IT Suite.vbs`. The tool opens in your browser at `http://127.0.0.1:8780/`.
4. Use **Close the suite** on the Home page to stop it.

It runs only on your own computer and listens only on `127.0.0.1`.

## Starting fresh

Open **Client master**, use **Sample Excel** for the layout (Name, PAN, Password), fill it in and **Import from Excel**, or add clients one by one. Then open **Tax payments**, tick clients and **Fetch from portal**.

## Files

```
IT Suite.vbs   double-click to start
Scripts/       the program (Python and web screens)
Data/          client master and results (created on first run; holds passwords)
Output/        Excel and PDF files
Support/       requirements and the installer
```

## Disclaimer

This tool drives a browser to log in to the Income Tax portal with **your own** credentials, the same way you would by hand. It is not affiliated with or endorsed by the Income Tax Department. Portal screens change, so a fetch can fail until the tool is updated. Check results against the portal before relying on them. Use it only for taxpayers and deductors whose logins you are authorised to use.

**Passwords are stored in plain text in the `Data` folder on your computer. Keep that folder private and never upload it.** The included `.gitignore` keeps `Data/` and `Output/` out of Git.

## License

[MIT](LICENSE)
