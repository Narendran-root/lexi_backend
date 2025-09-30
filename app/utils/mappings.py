#for future mappings
# app/mappings.py

# State mapping (extendable for all states later)
STATES = {
    "karnataka": 12,  # Example: replace with actual state_id from Jagriti if known
}

# Commissions mapping for Karnataka
KARNATAKA_COMMISSIONS = {
    "Bagalkot": 11290524,
    "Bangalore 1st & Rural Additional": 15290525,
    "Bangalore 2nd Additional": 12290525,
    "Bangalore 3rd Additional": 13290525,
    "Bangalore 4th Additional": 14290525,
    "Bangalore Urban": 11290525,
    "Belgaum": 11290527,
    "Bellary": 11290528,
    "Bengaluru Rural": 11290526,
    "Bidar": 11290529,
    "Bijapur": 11290530,
    "Chamrajnagar": 11290531,
    "Chikkaballapura": 11290630,
    "Chikmagalur": 11290532,
    "Chitradurga": 11290533,
    "Dakshina Kannada": 11290534,
    "Davangere": 11290535,
    "Dharwad": 11290536,
    "Gadag": 11290537,
    "Gulbarga": 11290538,
    "Hassan": 11290539,
    "Haveri": 11290540,
    "Kodagu": 11290541,
    "Kolar": 11290542,
    "Koppal": 11290543,
    "Mandya": 11290544,
    "Mysore": 11290545,
    "Raichur": 11290546,
    "Ramanagar": 11290631,
    "Shimoga": 11290547,
    "Tumkur": 11290548,
    "Udupi": 11290549,
    "Uttara Kannda": 11290550,
    "Yadagiri": 11290635,
}

# Example utility function
def get_commission_id(state: str, commission_name: str) -> int | None:
    """Return commission ID for given state and commission name."""
    if state.lower() == "karnataka":
        return KARNATAKA_COMMISSIONS.get(commission_name)
    return None
