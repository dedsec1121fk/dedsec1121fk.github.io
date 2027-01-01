# DedSec Project — Official Website

<details>
<summary><strong>English</strong></summary>

This repository contains the bilingual DedSec Project website, the programming and troubleshooting knowledge library, and the tools that build and audit the site. This is the production source repository for [ded-sec.space](https://ded-sec.space/). Cloudflare builds and audits the `main` profile into `.site-publish` on each main-branch update; generated root folders have been removed from source control and are recreated only in the build output. Test and backup repositories remain separate.

## Apps

[ARM64 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSec-Launcher-3.3.154-ARM64.apk) · [ARMv7 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSec-Launcher-3.3.154-ARM.apk) · [DedSec Terminal](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSec-Terminal-0.15.apk) · [Terminal guide](https://github.com/dedsec1121fk/Android-Apps/blob/361456ad659bf07a95d623e811456c5292d06b89/Python-to-APK-AI-Toolkit/projects/AndroidAppLauncher/terminal/README.md) · [Portable Linux](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSecDesktop-Linux.tar.gz) · [Linux runtime](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/dedsec-desktop-runtime_0.2.6_amd64.deb) · [Linux launcher](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/dedsec-desktop_0.2.6_all.deb) · [Test coverage](https://github.com/dedsec1121fk/DedSec-Project/blob/main/Apps/Release-Notes/3.3.154-tests.md)

Signed preview for Android 8 and later. Choose the smaller ARM64 APK on 64-bit ARM Android. The ARMv7 download covers both 32-bit and 64-bit ARM. For a fresh install or an update from 3.3.152 or 3.3.153, open the completed 3.3.154 APK in Downloads. Keep the existing app installed. If Android rejects the package, check the version, SHA-256 and signing certificate.

Open Launcher Settings → Screen time and app pauses to pause launches for 15, 30 or 60 minutes or until midnight. Daily limits on installed apps use Android usage access. These controls cover launches through DedSec only. Running apps stay open. Terminal 0.15 keeps interpreter paths stable during updates and finds pip commands. Preview installations with pkg install --dry-run, check installed files with pkg check and repair a package with pkg reinstall. It comes with 53 offline packages such as Bash, Python, Git and tmux. Use Packages to install compatible tools from Termux Main. For an interactive window over other apps, choose Float and allow overlay access. The two editions have separate workspaces. Some packages and official plugins still require Termux. PDFs go to Downloads/DedSec Terminal. Linux can save the session and free RAM when idle. Keep Termux Family for its packages and plugins.

[All apps](https://github.com/dedsec1121fk/DedSec-Project/tree/main/Apps) · DedSec Launcher 3.3.154 shows gray icons for nine optional apps.

Long-press a widget to move it. Drag one of the handles to resize it.

**Missing the Unstoppable Wallet shortcut?** Choose **Settings → Reset icon positions**. This resets icon positions and restores the shortcut in Favorites, Pre-Installed Apps and F-Droid Apps. It keeps your other favorites and folders. **Reset Home and drawer** also restores the shortcut, rebuilds the layout and makes hidden apps visible again. Neither option installs the wallet.

CELL shows actual download and upload rates in bytes per second. The five Termux shortcuts share **Termux Family**. **F-Droid Apps** contains F-Droid, Thunderbird, HeliBoard and Unstoppable Wallet. The wallet is an optional shortcut. Tap it to install from the repository or F-Droid, or choose **Uninstall** to remove the shortcut.

The launcher checks for updates on Sunday at 00:00 local time and retries missed checks. Choose Download, No or Later separately for the launcher, offline website and Save DedSec Project. Later reminds you in about 24 hours. Review pending downloads in Settings if notifications are off. Installing an APK still needs confirmation. Developer Base now includes Android Savior.py in English and Greek.

<details><summary><strong>Files and folders explained</strong></summary>

| Path | What it contains and when to edit it |
| --- | --- |
| `index.html` | Local source entry point. Redirects to `DedSec-Project-Website/index.html` while retaining the query and page route. |
| `DedSec-Project-Website/index.html` | Website homepage, navigation, footer and declarations for knowledge files loaded on demand. |
| `DedSec-Project-Website/assets/` | Shared themes, galaxy artwork, startup loader, homepage UI, Markdown renderer, full-site search, Copy/Back controls and cookie preferences. `page-controls.js` also supplies the translated website-repository footer link on subpages. |
| `DedSec-Project-Website/data/` | Deployable JavaScript lesson catalogues and enrichment records. `site-search.js` is the generated website-page search index; `tikdev-weekly.json` holds refreshed discovery data. These files are not all downloaded at startup. |
| `DedSec-Project-Website/dedsec/Pages/` | English project pages, including installation, tools, FAQ, privacy and contact. |
| `DedSec-Project-Website/dedsec/Assistance/` | English standalone troubleshooting guides. |
| `DedSec-Project-Website/dedsec/el/` | Greek counterparts of the project pages and Assistance guides. |
| `DedSec-Project-Website/dedsec/Assets/` | Imported project styles, scripts, logos and locally hosted font assets. |
| `DedSec-Project-Website/dedsec/Favicons/` | Browser icons. The adjacent `site.webmanifest` describes application icons and presentation. |
| `DedSec-Project-Website/dedsec/Other Files/`, `DedSec-Project-Website/dedsec/scripts/` | Supporting imported project files. Preserve their references when maintaining the project pages. |
| `DedSec-Project-Website/TikDev.html` | Implementation of TikDev, the website’s built-in GitHub discovery view. Live discovery requires Internet. |
| `DedSec-Project-Website/offline-worker.js` | Verifies and caches the basic DedSec startup bundle. It does not preload the entire knowledge archive. |
| `Developer's Mind/Keep Programming Alive/English/`, `Greek/` | Canonical bilingual lesson sources, examples and reference material. Keep source lessons and deployed catalogue records synchronized. |
| `Developer's Mind/` other files | Anonymous working-method material, English/Greek thinking profiles, the import manifest and maintainer contract. This is a transferable method library, not a personal biography. |
| `Documentation/English/`, `Documentation/Greek/` | Paired guides for human and AI maintainers: architecture, knowledge editing, themes, search, builds and publication audits. |
| `Documentation/RULES.md` | Required maintenance and editorial rules. Read before making changes. |
| `Documentation/*.json`, other review notes | Audit inventories, source hashes, executed-example evidence and recorded review limitations. A report describes its recorded run; current workflow results determine current release status. |
| `Deployment/README.md` | Explains generated publication files and the available deployment profiles. |
| `scripts/` | Search generation, catalogue and duplicate checks, example verification, unit tests, portable builds, publication audits and Chromium checks. Import/migration scripts are separate from normal builds. |
| `account-service/` | Shared Cloudflare account Worker, private D1 migrations, limits and encrypted sponsor catalogue. See [accounts guide](Documentation/English/21_PRIVATE_ACCOUNTS.md); no credentials or plaintext reward scripts belong here. |
| `.github/workflows/` | Validation/Test deployment and scheduled TikDev refresh automation. |
| `.gitignore`, `.nojekyll` | Git exclusions for generated/local files and the static-hosting marker. |
| `LICENSE` | Project ownership and usage terms. Component-specific notices remain relevant to the files they cover. |

</details>

<details><summary><strong>Run, build and generated files</strong></summary>

From the repository root, serve the local source and open `http://127.0.0.1:8765/DedSec-Project-Website/`:

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Prepare and audit the Test publication:

```sh
python3 -m pip install mistune==3.2.0
python3 scripts/build_site_search.py
python3 scripts/build_portable_site.py --target test --output .site-publish
python3 scripts/audit_publication.py --output .site-publish
```

The generated `.site-publish/` directory contains the deployable website, `learn/{en,el}/` article previews, linked raw sources, `sitemap.xml`, `robots.txt`, `llms.txt`, `llms-full.txt`, `deployment-manifest.json` and `startup-manifest.json`. The startup manifest selects only basic DedSec pages and their presentation dependencies; it is not a list of everything to download. Test remains **noindex** and has no production `CNAME`. Building `main` or `backup` locally does not publish to either repository.

The loader prepares basic pages, images, themes and fonts. Knowledge databases and the full-site search index load when a topic, lesson or search requires them. Search returns complete matching passages, opens their destination and highlights the text. Quoted phrases, exclusions, OR, language/type/topic filters and title typo recovery are supported. Lessons provide Copy controls; themes and navigation work in both languages. Locally served complete downloads support offline reading; remote GitHub services require connectivity.

</details>

<details><summary><strong>Maintenance and verification</strong></summary>

Optional accounts open in an overlay backed by the secure Cloudflare portal. The same source builds for Test, main and backup; the account component has a floating TXT window and password recovery/change controls. Registration requires first/last name, repeated email and date of birth; the server computes age (18–130), without a manual age field. An optional referral code can be entered or prefilled from an invitation. Users can copy the code alone or the invitation link, and see pending/qualified referrals and progress to the next gift. Changing a password or email requires a verified current email. After account deletion, the service requests a confirmation email and returns the user home; notification failure does not undo deletion. They support private TXT/folder notes, pinning, TXT/ZIP export, recovery and server-enforced limits of 300 accounts, 444 unique signed-in users per Athens day, and 400 MB total notes (900 KB per account, decimal units). Each additional three qualified referrals unlock one encrypted sponsor script: 3, 6, 9 and so on. Email verification uses the configured sender; rewards remain locked until ownership is verified. [Account implementation and activation](Documentation/English/21_PRIVATE_ACCOUNTS.md). Browser-only notes require explicit opt-in, with a cache/site-data loss warning and quota-checked cloud merge. The manual Test email workflow reads private Actions secrets; no credentials belong in this public repository. Sitemap/LLM exports always link to the main domain.

Edit the existing canonical lesson before creating an overlapping topic. Preserve stable IDs, English/Greek parity, literal commands and source/catalogue agreement. Avoid duplicate lessons, repeated boilerplate and filler. Do not add personal conversations, credentials or private repository contents to Developer's Mind. Do not run `scripts/import_dedsec.py` as a routine build step: it can replace curated source files.

Run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p 'test_*.py'`. The repository workflow also runs knowledge/search audits, executable examples, build/link/SEO/LLM checks and Chromium checks in both themes. See [reader and search maintenance](Documentation/English/19_FIELD_NOTES_AND_READER.md) and [publication audit](Documentation/English/20_PUBLICATION_AUDIT.md). Check results for the exact commit being published; static checks do not certify every technical claim, device or external service.

</details>

</details>

<details>
<summary><strong>Ελληνικά</strong></summary>

Το αποθετήριο περιέχει τη δίγλωσση ιστοσελίδα DedSec Project, τη βιβλιοθήκη προγραμματισμού και αντιμετώπισης προβλημάτων, καθώς και τα εργαλεία δημιουργίας και ελέγχου. Αποτελεί την πηγή της παραγωγικής ιστοσελίδας [ded-sec.space](https://ded-sec.space/). Το Cloudflare δημιουργεί και ελέγχει το προφίλ `main` στον φάκελο `.site-publish` σε κάθε ενημέρωση του main· οι παραγόμενοι φάκελοι αφαιρέθηκαν από το repository και αναδημιουργούνται μόνο στην έξοδο build. Test και backup παραμένουν ξεχωριστά.

## Εφαρμογές

[ARM64 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSec-Launcher-3.3.154-ARM64.apk) · [ARMv7 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSec-Launcher-3.3.154-ARM.apk) · [DedSec Terminal](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSec-Terminal-0.15.apk) · [Οδηγός Terminal](https://github.com/dedsec1121fk/Android-Apps/blob/361456ad659bf07a95d623e811456c5292d06b89/Python-to-APK-AI-Toolkit/projects/AndroidAppLauncher/terminal/README.md) · [Φορητό Linux](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/DedSecDesktop-Linux.tar.gz) · [Linux runtime](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/dedsec-desktop-runtime_0.2.6_amd64.deb) · [Linux launcher](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.154-test-53131087301/dedsec-desktop_0.2.6_all.deb) · [Τι ελέγχθηκε](https://github.com/dedsec1121fk/DedSec-Project/blob/main/Apps/Release-Notes/3.3.154-tests.md)

Υπογεγραμμένη δοκιμαστική έκδοση για Android 8 ή νεότερο. Σε Android ARM 64 bit επίλεξε το μικρότερο APK ARM64. Η λήψη ARMv7 καλύπτει ARM 32 και 64 bit. Για νέα εγκατάσταση ή ενημέρωση από 3.3.152 ή 3.3.153, άνοιξε το APK 3.3.154 στις Λήψεις αφού ολοκληρωθεί η λήψη. Κράτησε την υπάρχουσα εφαρμογή εγκατεστημένη. Αν το Android απορρίψει το πακέτο, έλεγξε την έκδοση, το SHA-256 και την υπογραφή.

Άνοιξε Ρυθμίσεις Launcher → Χρόνος οθόνης και παύση εφαρμογών για παύση 15, 30 ή 60 λεπτών ή μέχρι τα μεσάνυχτα. Τα ημερήσια όρια εγκατεστημένων εφαρμογών χρειάζονται πρόσβαση χρήσης. Ισχύουν μόνο για εκκινήσεις μέσω DedSec. Οι ανοιχτές εφαρμογές συνεχίζουν να λειτουργούν. Το Terminal 0.15 διατηρεί σταθερή τη διαδρομή του διερμηνέα στις ενημερώσεις και βρίσκει τις εντολές του pip. Δοκίμασε pkg install --dry-run για προεπισκόπηση, pkg check για έλεγχο και pkg reinstall για επανεγκατάσταση. Περιλαμβάνει 53 πακέτα για χρήση εκτός σύνδεσης, μεταξύ τους Bash, Python, Git και tmux. Από τα Πακέτα εγκαθιστάς συμβατά εργαλεία από το Termux Main. Για διαδραστικό παράθυρο πάνω από άλλες εφαρμογές επίλεξε Παράθυρο και δώσε άδεια επικάλυψης. Οι δύο εκδόσεις έχουν χωριστούς χώρους εργασίας. Ορισμένα πακέτα και τα επίσημα πρόσθετα χρειάζονται το Termux. Τα PDF αποθηκεύονται στις Λήψεις/DedSec Terminal. Το Linux μπορεί να αποθηκεύει και να αποδεσμεύει RAM σε αδράνεια. Ο φάκελος Termux Family παραμένει διαθέσιμος.

[Όλες οι εφαρμογές](https://github.com/dedsec1121fk/DedSec-Project/tree/main/Apps) · Ο DedSec Launcher 3.3.154 εμφανίζει γκρι εικονίδια για εννέα προαιρετικές εφαρμογές.

Κράτησε πατημένο ένα widget για να το μετακινήσεις. Για αλλαγή μεγέθους σύρε μία από τις λαβές του.

**Λείπει η συντόμευση του Unstoppable Wallet;** Επίλεξε **Ρυθμίσεις → Επαναφορά θέσεων εικονιδίων**. Η συντόμευση επιστρέφει στα Αγαπημένα, στις Προεγκατεστημένες εφαρμογές και στον φάκελο F-Droid Apps. Τα εικονίδια αλλάζουν θέση, αλλά διατηρείς τα υπόλοιπα αγαπημένα και τους φακέλους σου. Η **Επαναφορά αρχικής και συρταριού** επαναφέρει επίσης τη συντόμευση, δημιουργεί ξανά τη διάταξη και εμφανίζει τις κρυφές εφαρμογές. Καμία επιλογή δεν εγκαθιστά το πορτοφόλι.

Το CELL δείχνει ταχύτητα λήψης και αποστολής σε byte ανά δευτερόλεπτο. Οι πέντε συντομεύσεις Termux βρίσκονται στο **Termux Family**. Στον φάκελο **F-Droid Apps** θα βρεις F-Droid, Thunderbird, HeliBoard και Unstoppable Wallet. Το πορτοφόλι είναι προαιρετικό. Πάτησε τη συντόμευση για εγκατάσταση από το αποθετήριο ή το F-Droid ή επίλεξε **Απεγκατάσταση** για να αφαιρέσεις τη συντόμευση.

Ο έλεγχος γίνεται κάθε Κυριακή στις 00:00 τοπική ώρα και επαναλαμβάνεται αν χαθεί. Επίλεξε Λήψη, Όχι ή Αργότερα χωριστά για launcher, τοπικό ιστότοπο και Save DedSec Project. Η υπενθύμιση έρχεται περίπου σε 24 ώρες. Αν έκλεισες τις ειδοποιήσεις, δες τις εκκρεμείς λήψεις στις ρυθμίσεις. Η εγκατάσταση APK χρειάζεται επιβεβαίωση. Η Βάση Προγραμματιστή περιλαμβάνει πλέον το Android Savior.py στα ελληνικά και στα αγγλικά.

<details><summary><strong>Τι περιέχουν τα αρχεία και οι φάκελοι</strong></summary>

| Διαδρομή | Περιεχόμενο και χρήση |
| --- | --- |
| `index.html` | Αρχικό σημείο τοπικής προεπισκόπησης. Ανακατευθύνει στο `DedSec-Project-Website/index.html`, διατηρώντας το ερώτημα και τη διαδρομή σελίδας. |
| `DedSec-Project-Website/index.html` | Αρχική ιστοσελίδας, πλοήγηση, υποσέλιδο και δηλώσεις αρχείων γνώσεων που φορτώνονται όταν χρειάζονται. |
| `DedSec-Project-Website/assets/` | Κοινά θέματα, γαλαξιακά γραφικά, οθόνη φόρτωσης, διεπαφή αρχικής, απόδοση Markdown, συνολική αναζήτηση, Αντιγραφή/Πίσω και προτιμήσεις cookies. Το `page-controls.js` προσθέτει και τον μεταφρασμένο σύνδεσμο αποθετηρίου ιστοσελίδας στα υποσέλιδα υποσελίδων. |
| `DedSec-Project-Website/data/` | Κατάλογοι μαθημάτων και επεκτάσεις σε JavaScript. Το `site-search.js` είναι το παραγόμενο ευρετήριο σελίδων και το `tikdev-weekly.json` περιέχει ανανεωμένα δεδομένα ανακάλυψης. Δεν κατεβαίνουν όλα στην εκκίνηση. |
| `DedSec-Project-Website/dedsec/Pages/` | Αγγλικές σελίδες έργου: εγκατάσταση, εργαλεία, συχνές ερωτήσεις, απόρρητο, επικοινωνία και άλλες πληροφορίες. |
| `DedSec-Project-Website/dedsec/Assistance/` | Αυτοτελείς αγγλικοί οδηγοί αντιμετώπισης προβλημάτων. |
| `DedSec-Project-Website/dedsec/el/` | Ελληνικές εκδόσεις των σελίδων έργου και των οδηγών Βοήθειας. |
| `DedSec-Project-Website/dedsec/Assets/` | Εισαγόμενα CSS, scripts, λογότυπα και τοπικά αρχεία γραμματοσειρών. |
| `DedSec-Project-Website/dedsec/Favicons/` | Εικονίδια προγράμματος περιήγησης. Το γειτονικό `site.webmanifest` περιγράφει εικονίδια εφαρμογής και εμφάνιση. |
| `DedSec-Project-Website/dedsec/Other Files/`, `DedSec-Project-Website/dedsec/scripts/` | Συνοδευτικά εισαγόμενα αρχεία έργου. Διατήρησε τις παραπομπές τους κατά τη συντήρηση σελίδων. |
| `DedSec-Project-Website/TikDev.html` | Υλοποίηση του TikDev, της ενσωματωμένης λειτουργίας ανακάλυψης GitHub της ιστοσελίδας. Η ζωντανή ανακάλυψη απαιτεί Internet. |
| `DedSec-Project-Website/offline-worker.js` | Ελέγχει και αποθηκεύει το βασικό σύνολο εκκίνησης DedSec. Δεν προφορτώνει ολόκληρη τη βιβλιοθήκη γνώσεων. |
| `Developer's Mind/Keep Programming Alive/English/`, `Greek/` | Αυθεντικές δίγλωσσες πηγές μαθημάτων, παραδείγματα και υλικό αναφοράς. Διατήρησε συγχρονισμένα μαθήματα και δημοσιευμένους καταλόγους. |
| Υπόλοιπα αρχεία `Developer's Mind/` | Ανώνυμες μέθοδοι εργασίας, ελληνικά/αγγλικά προφίλ σκέψης, κατάλογος εισαγωγής και οδηγίες συντήρησης. Πρόκειται για μεταφέρσιμες μεθόδους, όχι προσωπική βιογραφία. |
| `Documentation/English/`, `Documentation/Greek/` | Αντίστοιχοι οδηγοί για ανθρώπους και AI: αρχιτεκτονική, συντήρηση γνώσεων, θέματα, αναζήτηση, δημιουργία και έλεγχος δημοσίευσης. |
| `Documentation/RULES.md` | Υποχρεωτικοί κανόνες συντήρησης και επιμέλειας. Διάβασέ τους πριν από αλλαγές. |
| `Documentation/*.json`, άλλες σημειώσεις ελέγχου | Κατάλογοι ελέγχων, hashes πηγών, αποδείξεις εκτέλεσης παραδειγμάτων και καταγεγραμμένοι περιορισμοί. Κάθε αναφορά αφορά τη δική της εκτέλεση· το τρέχον workflow δείχνει την κατάσταση της τρέχουσας έκδοσης. |
| `Deployment/README.md` | Εξηγεί τα παραγόμενα αρχεία δημοσίευσης και τα διαθέσιμα προφίλ. |
| `scripts/` | Δημιουργία αναζήτησης, έλεγχοι καταλόγων/διπλοτύπων, επαλήθευση παραδειγμάτων, δοκιμές, φορητά builds, έλεγχοι δημοσίευσης και Chromium. Οι μεταναστεύσεις/εισαγωγές δεν αποτελούν συνηθισμένο build. |
| `account-service/` | Κοινός Worker λογαριασμών Cloudflare, migrations ιδιωτικής D1, όρια και κρυπτογραφημένος κατάλογος ανταμοιβών. Δες [οδηγό λογαριασμών](Documentation/Greek/21_ΙΔΙΩΤΙΚΟΙ_ΛΟΓΑΡΙΑΣΜΟΙ.md)· δεν αποθηκεύονται εδώ διαπιστευτήρια ή μη κρυπτογραφημένα scripts ανταμοιβών. |
| `.github/workflows/` | Αυτοματισμοί ελέγχου/δημοσίευσης Test και προγραμματισμένης ανανέωσης TikDev. |
| `.gitignore`, `.nojekyll` | Εξαιρέσεις παραγόμενων/τοπικών αρχείων από το Git και ένδειξη στατικής φιλοξενίας. |
| `LICENSE` | Όροι κυριότητας και χρήσης έργου. Οι ειδικές γνωστοποιήσεις επιμέρους στοιχείων αφορούν τα αντίστοιχα αρχεία. |

</details>

<details><summary><strong>Τοπική λειτουργία, δημιουργία και παραγόμενα αρχεία</strong></summary>

Από τη ρίζα του αποθετηρίου εκτέλεσε τον τοπικό server και άνοιξε `http://127.0.0.1:8765/DedSec-Project-Website/`:

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Δημιουργία και έλεγχος δημοσίευσης Test:

```sh
python3 -m pip install mistune==3.2.0
python3 scripts/build_site_search.py
python3 scripts/build_portable_site.py --target test --output .site-publish
python3 scripts/audit_publication.py --output .site-publish
```

Ο παραγόμενος φάκελος `.site-publish/` περιέχει τη δημοσιεύσιμη ιστοσελίδα, άρθρα `learn/{en,el}/`, συνδεδεμένες πηγές, `sitemap.xml`, `robots.txt`, `llms.txt`, `llms-full.txt`, `deployment-manifest.json` και `startup-manifest.json`. Το manifest εκκίνησης επιλέγει μόνο βασικές σελίδες DedSec και πόρους εμφάνισης· δεν αποτελεί λίστα για λήψη όλου του περιεχομένου. Το Test παραμένει **noindex**, χωρίς παραγωγικό `CNAME`. Το τοπικό build προφίλ `main` ή `backup` δεν δημοσιεύει στα αντίστοιχα αποθετήρια.

Η φόρτωση προετοιμάζει βασικές σελίδες, εικόνες, θέματα και γραμματοσειρές. Οι βάσεις γνώσεων και το ευρετήριο συνολικής αναζήτησης φορτώνονται όταν ανοίξεις θέμα, μάθημα ή χρησιμοποιήσεις αναζήτηση. Τα αποτελέσματα δείχνουν πλήρη σχετικά αποσπάσματα, ανοίγουν τον προορισμό και επισημαίνουν το κείμενο. Υποστηρίζονται φράσεις σε εισαγωγικά, εξαιρέσεις, OR, φίλτρα γλώσσας/τύπου/θέματος και μικρά λάθη τίτλων. Τα μαθήματα διαθέτουν Αντιγραφή· θέματα και πλοήγηση λειτουργούν και στις δύο γλώσσες. Πλήρες πακέτο μέσω τοπικού server επιτρέπει ανάγνωση εκτός σύνδεσης· οι απομακρυσμένες υπηρεσίες GitHub απαιτούν σύνδεση.

</details>

<details><summary><strong>Συντήρηση και επαλήθευση</strong></summary>

Οι προαιρετικοί λογαριασμοί ανοίγουν σε overlay της ασφαλούς πύλης Cloudflare. Η ίδια πηγή χτίζεται για Test, κύρια και backup ιστοσελίδα, με αιωρούμενα TXT και επαναφορά/αλλαγή κωδικού. Η εγγραφή απαιτεί όνομα/επώνυμο, επανάληψη email και ημερομηνία γέννησης· η ηλικία (18–130) υπολογίζεται στον server χωρίς χειροκίνητο πεδίο. Προαιρετικός κωδικός referral εισάγεται ή προσυμπληρώνεται από πρόσκληση. Ο χρήστης αντιγράφει μόνο τον κωδικό ή ολόκληρο το link και βλέπει εκκρεμή/έγκυρα referrals και πρόοδο προς το επόμενο δώρο. Αλλαγή κωδικού ή email επιτρέπεται μόνο με επιβεβαιωμένο τρέχον email. Μετά τη διαγραφή ζητείται αποστολή email επιβεβαίωσης και γίνεται επιστροφή στην αρχική· αποτυχία ειδοποίησης δεν αναιρεί τη διαγραφή. Υποστηρίζουν ιδιωτικά TXT/φακέλους, καρφιτσώματα, εξαγωγή TXT/ZIP, ανάκτηση και όρια server: 300 λογαριασμοί, 444 μοναδικοί συνδεδεμένοι χρήστες ανά ημέρα Αθήνας, 400 MB συνολικά και 900 KB ανά λογαριασμό με δεκαδικές μονάδες. Κάθε τρία επιπλέον έγκυρα referrals ξεκλειδώνουν ένα κρυπτογραφημένο script: 3, 6, 9 κ.ο.κ. Η επιβεβαίωση email χρησιμοποιεί τον ρυθμισμένο αποστολέα· οι ανταμοιβές μένουν κλειδωμένες μέχρι να επαληθευτεί κατοχή. [Υλοποίηση και ενεργοποίηση](Documentation/Greek/21_ΙΔΙΩΤΙΚΟΙ_ΛΟΓΑΡΙΑΣΜΟΙ.md). Τοπικές σημειώσεις μόνο με ρητή επιλογή, προειδοποίηση καθαρισμού δεδομένων και συγχώνευση cloud εντός ορίων. Το χειροκίνητο email workflow του Test διαβάζει ιδιωτικά Actions secrets· ποτέ credentials στο δημόσιο repository. Sitemap/LLM δείχνουν πάντα στο κύριο domain.

Επέκτεινε το υπάρχον αυθεντικό μάθημα πριν δημιουργήσεις παρόμοιο θέμα. Διατήρησε μοναδικά ID, ισοδύναμο αγγλικό/ελληνικό περιεχόμενο, ακριβείς εντολές και συμφωνία πηγών/καταλόγου. Απόφυγε διπλότυπα, επαναλαμβανόμενα γενικόλογα κείμενα και περιττό υλικό. Μην εισάγεις προσωπικές συνομιλίες, μυστικά ή ιδιωτικό κώδικα στο Developer's Mind. Μην εκτελείς το `scripts/import_dedsec.py` σε συνηθισμένο build: μπορεί να αντικαταστήσει επιμελημένες πηγές.

Εκτέλεσε `python3 scripts/validate.py` και `python3 -m unittest discover -s scripts -p 'test_*.py'`. Το workflow ελέγχει επίσης γνώση/αναζήτηση, εκτελέσιμα παραδείγματα, builds, συνδέσμους, SEO/LLM και Chromium στα δύο θέματα. Δες [συντήρηση ανάγνωσης και αναζήτησης](Documentation/Greek/19_ΤΕΧΝΙΚΕΣ_ΣΗΜΕΙΩΣΕΙΣ_ΚΑΙ_ΠΛΟΗΓΗΣΗ.md) και [έλεγχο δημοσίευσης](Documentation/Greek/20_ΕΛΕΓΧΟΣ_ΔΗΜΟΣΙΕΥΣΗΣ.md). Εξέτασε τα αποτελέσματα του συγκεκριμένου commit που δημοσιεύεται· οι στατικοί έλεγχοι δεν πιστοποιούν κάθε τεχνικό ισχυρισμό, συσκευή ή εξωτερική υπηρεσία.

</details>

</details>
