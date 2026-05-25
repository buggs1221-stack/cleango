from pathlib import Path

replacements = [
    ('4.9â˜…', '4.9\u2605'),
    ('Book Now â†’', 'Book Now \u2192'),
    ('Book a Cleaning â†’', 'Book a Cleaning \u2192'),
    ('Book a Service â†’', 'Book a Service \u2192'),
    ('Claim This Offer â†’', 'Claim This Offer \u2192'),
    ('Schedule Free Visit â†’', 'Schedule Free Visit \u2192'),
    ('Book Premium Clean â†’', 'Book Premium Clean \u2192'),
    ('â†’', '\u2192'),
    ('â˜…', '\u2605'),
    ('Learn more <span>â†’</span>', 'Learn more <span>\u2192</span>'),
    ('ðŸ“ž', '\U0001F4DE'),
    ('ðŸ“', '\U0001F4CD'),
    ('ðŸ“§', '\U0001F4E7'),
    ('ðŸ•', '\U0001F552'),
    ('ðŸ”’', '\U0001F512'),
    ('Select a serviceâ€¦', 'Select a service\u2026'),
    ('special requirementsâ€¦', 'special requirements\u2026'),
    ('â”€â”€', '\u2500\u2500'),
    ('â•', '\u2500'),
    ('â•', '\u2500'),
    ('â”€', '\u2500'),
    ('â”', '\u2500'),
]

files = [Path('index.html'), Path('contact.html'), Path('services.html')]

for path in files:
    text = path.read_text(encoding='utf-8')
    original = text
    for old, new in replacements:
        text = text.replace(old, new)
    if text != original:
        path.write_text(text, encoding='utf-8')
        print(f'Updated {path}')
