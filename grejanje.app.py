import streamlit as st

def izracunaj_gubitke(povrsina, izolacija):
    gubici_po_m2 = {'slaba': 180, 'srednja': 125, 'dobra': 90}
    return povrsina * gubici_po_m2[izolacija]

def izracunaj_potrosnju(q, grejanje, cene):
    grejanje_info = {
        'Toplotna pumpa': {'tip': 'struja', 'efikasnost': 3.5},
        'Struja': {'tip': 'struja', 'efikasnost': 1.0},
        'Gas': {'tip': 'gas', 'efikasnost': 0.9},
        'Drva': {'tip': 'drva', 'efikasnost': 0.7}
    }

    ef = grejanje_info[grejanje]['efikasnost']
    tip = grejanje_info[grejanje]['tip']

    if grejanje == 'Toplotna pumpa':
        potrosnja = q / ef
    elif grejanje == 'Struja':
        potrosnja = q
    elif grejanje == 'Gas':
        potrosnja = q / ef / 10  # m³
    elif grejanje == 'Drva':
        potrosnja = q / ef / 5   # kg

    trosak = potrosnja * cene[tip]
    return round(potrosnja, 2), round(trosak, 2)

st.title("🏠 Kalkulator grejanja kuće")

# Ulazni podaci
povrsina = st.number_input("Ukupna površina kuće (m²)", min_value=20, value=120)
izolacija = st.selectbox("Izolacija objekta", ['slaba', 'srednja', 'dobra'])

# Grejanje po zonama
st.subheader("Zonsko grejanje (opciono)")
zone = {}
ukupna_zonska_povrsina = 0
for zona in ['Dnevna soba', 'Spavaća soba', 'Kuhinja', 'Kupatilo']:
    aktivno = st.checkbox(f"Grejanje za zonu: {zona}")
    if aktivno:
        povrsina_zone = st.number_input(f"→ Površina zone {zona} (m²)", min_value=0, value=20)
        zone[zona] = povrsina_zone
        ukupna_zonska_povrsina += povrsina_zone

# Spoljna temperatura (opciono)
spoljna_temp = st.slider("Prosečna spoljna temperatura zimi (°C)", -20, 10, value=0)

# Cene energenata
st.subheader("Cene energenata")
cene = {
    'struja': st.number_input("Cena struje (€/kWh)", value=0.13),
    'gas': st.number_input("Cena gasa (€/m³)", value=0.65),
    'drva': st.number_input("Cena drva (€/kg)", value=0.12)
}

# Izbor grejanja
grejanje = st.selectbox("Vrsta grejanja", ['Toplotna pumpa', 'Struja', 'Gas', 'Drva'])

# Izračunavanje
if st.button("Izračunaj"):
    povrsina_za_grejanje = ukupna_zonska_povrsina if ukupna_zonska_povrsina > 0 else povrsina
    q = izracunaj_gubitke(povrsina_za_grejanje, izolacija)
    potrosnja, trosak = izracunaj_potrosnju(q, grejanje, cene)

    st.success("📊 Rezultati")
    st.write(f"🔸 Površina za grejanje: {povrsina_za_grejanje} m²")
    st.write(f"🔸 Godišnji gubici toplote: {round(q, 2)} kWh")
    st.write(f"🔸 Potrošnja energenta: {potrosnja}")
    st.write(f"🔸 Godišnji trošak: {trosak} €")

    # Poređenje svih sistema
    st.subheader("📈 Poređenje svih sistema")
    for g in ['Toplotna pumpa', 'Struja', 'Gas', 'Drva']:
        p, t = izracunaj_potrosnju(q, g, cene)
        st.write(f"• {g}: {p} jedinica → {t} € godišnje")
