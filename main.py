import os

TEXT = """H0-2: AI-build one demo mobile booking page. Prompt: 'One-file HTML, tap-to-call, form emails clinic, mobile-first.' Host free on Netlify Drop, screenshot it.
H2-4: Google Maps 'dentist/plumber [city]': list 60 with no site/online booking but WhatsApp shown. Pain: after-hours bookings leak to rivals.
H4-8: WhatsApp each: 'Hi [Name], I built [Clinic] this booking page so patients book after hours: [link]. $149 flat, live today, no deposit, pay only on approval. Want it?' + screenshot. H28: 'Closing tonight—keep it or I delete the demo?'
H8-48: AI clones template per yes (logo/services/hours), form to their email, phone-test. Send preview + Stripe/PayPal $149 link; hand over only after payment clears.
Math: 4x$149=$596; need 4/60 paid (6.7%). If only 2 pay by H48 ($298), sell both review-request automation (post-visit SMS/email) $149ea=$596 total, and send 40 fresh demos H48-60.
$0 upfront: Netlify/Maps/WhatsApp free; payment fee comes out of sale."""

def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
