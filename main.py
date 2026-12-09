import os

TEXT = """H0-2: AI-build dentist demo booking page. Prompt: 'One-file HTML, tap-to-call, form emails clinic, mobile-first.' Host free on Netlify Drop; screenshot it.
H2-4: Google Maps 'dentist [city]': list 60 rated 4.3+ (50+ reviews), WhatsApp shown, no booking page. Pain: after-hours patients book rivals.
H4-8: WhatsApp each: 'Hi [Name], I built [Clinic] a page for after-hours bookings: [link]. $149 flat, live today, no deposit, pay only on approval. Keep it?' + screenshot. H28: 'Deleting demos tonight—keep yours?'
H12 checkpoint: <6 replies = bad list; pivot to plumbers/next city, resend by H16.
H8-48: Per yes, AI clones it (logo/services/hours), routes form to their email, test booking. Preview + Stripe/PayPal $149 link; domain/files transfer only after payment clears.
Math: 4x$149=$596 (4/60=6.7%). If 2 paid by H48 ($298): pitch both $149 review-request automation, send 40 fresh demos H48-56, close H64: two more sales=$596.
$0 upfront: Netlify/Maps/WhatsApp free; fees come out of sales."""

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
