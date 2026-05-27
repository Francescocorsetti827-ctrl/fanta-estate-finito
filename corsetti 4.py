import streamlit as st
import pandas as pd
import os

# Configurazione della pagina
st.set_page_config(page_title="Fantaestate", page_icon="☀️", layout="centered")

# --- DATABASE TEMPORANEO ---
if "classifica" not in st.session_state:
    st.session_state.classifica = pd.DataFrame(
        {
            "Partecipante": ["Corsetti", "Beatrice", "Alexandra", "Angelo", "Gabriele", "Giulia"],
             "Punti": [0, 0, 0, 0, 0, 0]
        }
    ).sort_values(by="Punti", ascending=False).reset_index(drop=True)

# Stato per gestire la pagina corrente
if "pagina" not in st.session_state:
    st.session_state.pagina = "🏆 Classifica"

st.title("☀️ Fantaestate ☀️")

# --- NUOVO MENU A PULSANTI (IN ALTO SULLA PAGINA) ---
col_nav1, col_nav2 = st.columns(2)
with col_nav1:
    if st.button("🏆 Vai alla Classifica", use_container_width=True):
        st.session_state.pagina = "🏆 Classifica"
        st.rerun()
with col_nav2:
    if st.button("🎯 Vai alle Missioni", use_container_width=True):
        st.session_state.pagina = "🎯 Tabellone Missioni"
        st.rerun()

st.write("---")

# --- PAGINA 1: CLASSIFICA ---
if st.session_state.pagina == "🏆 Classifica":
    st.header("🏆 Classifica Generale")
    st.write("attenti a bossetti!")
    
    # Mostra la tabella della classifica
    st.dataframe(st.session_state.classifica, use_container_width=True)
    
    st.write("---")
    
    # Caricamento della tua foto personalizzata
    nome_foto = "foto_capo.png"
    if os.path.exists(nome_foto):
        st.image(
            nome_foto,
            caption="viva la cagasburra!",
            use_container_width=True
        )
    else:
        st.warning(f"ℹ️ Per vedere la tua foto, inserisci il file '{nome_foto}' sul Desktop di fianco a questo file python!")

# --- PAGINA 2: MISSIONI CON BONUS/MALUS ---
elif st.session_state.pagina == "🎯 Tabellone Missioni":
    st.header("🎯 Missioni Estive")
    st.write("Seleziona chi ha tentato la missione. Se viene fatta male, scatterà il Malus!")

    missioni = [
        {
            "id": "correre",
            "Nome": "Corsa mattutina 🏃‍♂️",
            "Descrizione": "Alzati presto e vai a correre di mattina.",
            "Bonus": 40,
            "Malus": -40,
            "Dettaglio_Malus": "Ti sei girato dall'altra parte nel letto o hai camminato e basta! 🛌"
        },
        {
            "id": "messa_giostre",
            "Nome": "Fede o Portafoglio ⛪🎠",
            "Descrizione": "Vai a messa almeno due volte di fila alle 8 di mattina. Se fallisci, devi offrire due biglietti alle giostre a qualcuno del gruppo.",
            "Bonus": 40,
            "Malus": -40,
            "Dettaglio_Malus": "Hai saltato la sveglia o ti tocca sborsare i soldi per i biglietti! 💸"
        },
        {
            "id": "dj_strano",
            "Nome": "DJ, cambia musica! 🎧",
            "Descrizione": "Vai dal DJ e chiedigli di mettere canzoni palesemente strane o fuori contesto.",
            "Bonus": 40,
            "Malus": -40,
            "Dettaglio_Malus": "Ti sei vergognato o il DJ ti ha guardato malissimo e sei scappato! 🤫"
        },
        {
            "id": "scarpe_spaiate",
            "Nome": "Stile alternativo 👟👞",
            "Descrizione": "Esci di casa indossando due scarpe completamente diverse per un pomeriggio intero.",
            "Bonus": 40,
            "Malus": -40,
            "Dettaglio_Malus": "Ti sei cambiato prima della fine del pomeriggio o non hai avuto il coraggio di farlo! 🤡"
        },
        {
            "id": "rincorrere_sconosciuto",
            "Nome": "Il provocatore 🏃‍♂️🤬",
            "Descrizione": "Rincorri uno sconosciuto per strada insultandolo (ovviamente in modo goliardico o scherzoso!).",
            "Bonus": 40,
            "Malus": -40,
            "Dettaglio_Malus": "Hai beccato quello sbagliato e hai dovuto chiedere scusa piangendo! 🥊"
        },
        {
            "id": "foto_pelato",
            "Nome": "Cacciatore di teste pelate 👨‍🦲📸",
            "Descrizione": "Fai una foto ad una persona pelata (ogni volta deve essere un pelato diverso!).",
            "Bonus": 5,
            "Malus": -5,
            "Dettaglio_Malus": "Ti hanno sgamato mentre facevi la foto senza farti i fatti tuoi! 🔍"
        },
        {
            "id": "gelato_pistacchio_caramello",
            "Nome": "Gusto strong 🍦",
            "Descrizione": "Prendi e mangia un cono o una coppetta al gusto pistacchio e caramello.",
            "Bonus": 5,
            "Malus": -5,
            "Dettaglio_Malus": "Hai preso la vaniglia perché avevi paura del mix! 🍦"
        },
        {
            "id": "maledetto_67",
            "Nome": "L'incubo del 67 🔢",
            "Descrizione": "Ogni volta che vedi il numero 67 nella vita reale, devi mandare una foto nel gruppo (Non vale se lo vedi sui social o nella percentuale della batteria!).",
            "Bonus": 5,
            "Malus": -5,
            "Dettaglio_Malus": "L'hai visto su un cartello o una targa ma ti sei dimenticato di fare la foto! 👁️‍🗨️"
        },
        {
            "id": "shottino_acqua",
            "Nome": "L'alcolista sobrio 💧🥃",
            "Descrizione": "Vai al bancone del bar e chiedi seriamente uno shottino di acqua liscia o frizzante.",
            "Bonus": 5,
            "Malus": -5,
            "Dettaglio_Malus": "Il barista ti ha riso in faccia e hai ordinato una birra per la vergogna! 🧊"
        },
        {
            "id": "sempre_sagra",
            "Nome": "Re delle Sagre 🎪🌭",
            "Descrizione": "Non saltare un colpo: vai sempre a ogni singola sagra della zona.",
            "Bonus": 5,
            "Malus": -5,
            "Dettaglio_Malus": "Sei rimasto a casa a mangiare un'insalatina invece di andare a fare serata! 🥗"
        },
        {
            "id": "albero",
            "Nome": "Tarzan estivo 🌳🐒",
            "Descrizione": "Arrampicati su un albero ad almeno 2 metri d'altezza.",
            "Bonus": 10,
            "Malus": -10,
            "Dettaglio_Malus": "Sei scivolato o non sei riuscito a staccare i piedi da terra! 🪵"
        },
        {
            "id": "arrosticini",
            "Nome": "Il cannibale d'Abruzzo 🍢",
            "Descrizione": "Mangia almeno 10 arrosticini di fila in una sola sessione.",
            "Bonus": 10,
            "Malus": -10,
            "Dettaglio_Malus": "Ti sei arreso al settimo arrosticino dicendo che eri pieno! 🍗"
        },
        {
            "id": "caramella_bambino",
            "Nome": "Il buon samaritano 🍬👶",
            "Descrizione": "Offri una caramella a un bambino (assicurati che i genitori non chiamino la polizia!).",
            "Bonus": 10,
            "Malus": -10,
            "Dettaglio_Malus": "La madre ti ha guardato malissimo o il bambino ha pianto! 🚨"
        },
        {
            "id": "balsorano_vecchio",
            "Nome": "Scalata a Balsorano Vecchio 🏔️🚶‍♂️",
            "Descrizione": "Sali su a Balsorano Vecchio rigorosamente a piedi partendo dal basso.",
            "Bonus": 10,
            "Malus": -10,
            "Dettaglio_Malus": "Hai chiesto un passaggio in macchina a metà strada o hai mollato! 🚗"
        },
        {
            "id": "mangiare_foglia",
            "Nome": "Dieta vegana estrema 🍃",
            "Descrizione": "Raccogli una foglia da un albero/pianta e mangiala sputando solo dopo averla masticata per bene.",
            "Bonus": 10,
            "Malus": -10,
            "Dettaglio_Malus": "L'hai sputata subito perché faceva schifo o hai finto di deglutire! 🌿"
        },
        {
            "id": "vestiti_cringe",
            "Nome": "Il re del Cringe 🦩👔",
            "Descrizione": "Esci in pubblico conciato con i vestiti più cringe e inguardabili che hai nell'armadio.",
            "Bonus": 10,
            "Malus": -10,
            "Dettaglio_Malus": "Ti sei messo una giacca normale per paura di essere giudicato! 🧥"
        },
        {
            "id": "tatuaggi_finti",
            "Nome": "Inchiostro fake 🦄✍️",
            "Descrizione": "Ricopriti di tatuaggi finti (quelli trasferibili con l'acqua o fatti a pennarello) ben visibili.",
            "Bonus": 10,
            "Malus": -10,
            "Dettaglio_Malus": "Si sono cancellati subito o li hai fatti dove non si vedevano! 🧼"
        },
        {
            "id": "bere_birra",
            "Nome": "Gozzo di ferro 🍺",
            "Descrizione": "Scolati una birra fresca tutta d'un fiato o durante una sfida.",
            "Bonus": 20,
            "Malus": -20,
            "Dettaglio_Malus": "Ti sei affogato al primo sorso o l'hai lasciata a metà! 🤢"
        },
        {
            "id": "selfie_sconosciuto",
            "Nome": "Faccia da schiaffi 📸👥",
            "Descrizione": "Fatti un selfie ravvicinato e sorridente insieme a uno sconosciuto totale.",
            "Bonus": 20,
            "Malus": -20,
            "Dettaglio_Malus": "Ti sei beccato un 'ma che vuoi?' e sei scappato senza foto! ❌"
        },
        {
            "id": "ig_sconosciuto",
            "Nome": "Il finto Tombeur de Femmes 📱💬",
            "Descrizione": "Vai da uno sconosciuto o una sconosciuta e chiedigli/le sfacciatamente il profilo Instagram.",
            "Bonus": 20,
            "Malus": -20,
            "Dettaglio_Malus": "Sei rimasto a fissare la persona senza spiccicare una parola! 🤐"
        },
        {
            "id": "video_sconosciuto",
            "Nome": "Intervista shock 📹🎙️",
            "Descrizione": "Fai un video con il telefono mentre parli e intrattieni una conversazione assurda con uno sconosciuto.",
            "Bonus": 20,
            "Malus": -20,
            "Dettaglio_Malus": "Hai stoppato il video prima del tempo per l'imbarazzo! 📉"
        },
        {
            "id": "foto_nemico",
            "Nome": "Amici mai 😡📸",
            "Descrizione": "Riuscire a farsi una foto (anche di nascosto o abbracciandolo forzatamente) con una persona che odi profondamente.",
            "Bonus": 20,
            "Malus": -20,
            "Dettaglio_Malus": "La rabbia ha preso il sopravvento o la persona ti ha mandato a quel paese! 🌋"
        }
    ]

    chi_ha_fatto = st.selectbox("Chi ha tentato la missione?", st.session_state.classifica["Partecipante"])

    st.write("---")

    for m in missioni:
        with st.expander(f"{m['Nome']} (Bonus: +{m['Bonus']} / Malus: {m['Malus']})"):
            st.write(f"**Obiettivo:** {m['Descrizione']}")
            st.write(f"⚠️ **Se fatta male:** {m['Dettaglio_Malus']}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button(f"Completata Bene! (+{m['Bonus']})", key=f"ok_{m['id']}"):
                    idx = st.session_state.classifica[st.session_state.classifica["Partecipante"] == chi_ha_fatto].index[0]
                    st.session_state.classifica.at[idx, "Punti"] += m['Bonus']
                    st.session_state.classifica = st.session_state.classifica.sort_values(by="Punti", ascending=False).reset_index(drop=True)
                    st.success(f"Grande! Assegnati +{m['Bonus']} punti a {chi_ha_fatto}!")
                    st.rerun()
                    
            with col2:
                if st.button(f"Fatta Male! ({m['Malus']})", key=f"fail_{m['id']}"):
                    idx = st.session_state.classifica[st.session_state.classifica["Partecipante"] == chi_ha_fatto].index[0]
                    st.session_state.classifica.at[idx, "Punti"] += m['Malus']
                    st.session_state.classifica = st.session_state.classifica.sort_values(by="Punti", ascending=False).reset_index(drop=True)
                    st.error(f"Malus applicato! Sifone estivo per {chi_ha_fatto}: {m['Malus']} punti!")
                    st.rerun()

    st.write("---")
    st.image(
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=800&q=80",
        caption="Pensa bene a come completare la sfida prima di agire!",
        use_container_width=True
    )