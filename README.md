# Lab 13_SE

## Configurazione dei PC dei laboratori
Prima di iniziare, configurare il PC del laboratorio seguendo **attentamente** la guida per l'installazione e la 
configurazione dei vari strumenti: [Guida esame in laboratorio v03.pdf](Guida%20esame%20in%20laboratorio%20v03.pdf).

La guida sarà disponibile anche sul Portale della Didattica e inserita nel progetto d'esame: conviene leggerla 
con calma anche prima dell'esame, per velocizzare l'avvio della prova.

> **NOTA BENE:** Sebbene durante la simulazione sia consentito l'accesso a Internet, durante l'esame sarà possibile 
> accedere esclusivamente agli indirizzi web riportati alla fine del file "_Guida esame in laboratorio v03.pdf_".

#### Argomenti

- Utilizzo di Grafi con la libreria [NetworkX](https://networkx.org/)
- Ricorsione

Il laboratorio è breve e serve anche a verificare che l'ambiente di lavoro (MySQL, Python, librerie, PyCharm) funzioni correttamente.

> #### Il seguente laboratorio **NON è oggetto di valutazione** e costituisce un'esercitazione in preparazione all'esame.

---
> **❗ ATTENZIONE:** 
>  Ricordare di effettuare il **fork** del repository principale, quindi clonare su PyCharm il **repository personale** 
> (https://github.com/my-github-username/Lab13_SE) e non quello principale.
> 
> In caso di dubbi consultare la guida caricata nel lab02: 
> https://github.com/Programmazione-Avanzata-2026-27/Lab02/blob/main/Guida.pdf
>
> Per il setup del database (XAMPP, DBeaver e creazione del database tramite il file `genes_small.sql`) fare riferimento alla spiegazione del Lab06.

---
## Interazioni tra geni
In questo laboratorio si richiede di sviluppare un'applicazione Python dotata di interfaccia grafica che analizzi 
le interazioni tra i geni di un organismo. I dati provengono dal database fornito, denominato `genes_small.sql`, che contiene 
le seguenti tabelle:

- `classificazione`: contiene i geni e la loro localizzazione nella cellula:
  - id_gene
  - localizzazione (nucleus, cytoplasm, mitochondria, ...)

- `gene`: contiene le funzioni svolte da ciascun gene, con una riga per ogni coppia (gene, funzione):
  - id
  - funzione
  - essenziale
  - cromosoma

- `interazione`: contiene le interazioni tra coppie di geni:
  - id_gene1
  - id_gene2
  - tipo (Genetic, Physical, Genetic-Physical)
  - correlazione (valore compreso tra -1 e 1)

![relazione_db.png](img/relazione_db.png)

Il database contiene qualche centinaio di geni e di interazioni. Alcune interazioni sono registrate in entrambi i versi 
(il gene A con il gene B, e il gene B con il gene A), mentre altre riguardano un gene con se stesso.

---
##  Interfaccia
Nel progetto di base, l'interfaccia grafica (file `view.py` e `controller.py`) è già implementata con il seguente 
layout:

![layout.png](img/layout.png)


## ESERCIZIO 1: Costruzione del grafo (GIÀ IMPLEMENTATO ✅)
Alla pressione del pulsante **«Crea grafo»** viene costruito un grafo **semplice, non orientato e pesato**, già 
implementato nel metodo `createGraph()` del `model`:

- I nodi rappresentano **tutti i geni** presenti in `classificazione`, inclusi quelli privi di interazioni.
- Due geni sono collegati se esiste almeno un'interazione tra di loro, in uno qualsiasi dei due versi. 
Un gene che interagisce con se stesso non genera archi.
- Il peso di un arco è la **correlazione** dell'interazione tra i due geni (può essere anche negativa).

L'interfaccia mostra il **numero di nodi** e il **numero di archi** del grafo. Questo esercizio non va implementato, ma è 
utile per verificare che database, librerie e ambiente di lavoro funzionino correttamente.

>💡 **Esempio di Funzionamento**: L'utente clicca sul pulsante "Crea grafo" → il programma mostra il numero di nodi 
> e di archi del grafo.

![esercizio1.png](img/esercizio1.png)


## ESERCIZIO 2: Ricerca cammino (DA IMPLEMENTARE 📝)
Dato il grafo costruito al punto precedente, permettere all'utente di inserire l'**ID** di un gene e un valore 
soglia **S** compreso tra 0.7 e 1. Alla pressione del pulsante **«Ricerca cammino»**, individuare mediante un algoritmo 
ricorsivo il cammino di costo massimo (inteso come somma dei pesi degli archi) che:
- parta dal gene selezionato;
- attraversi esclusivamente archi di peso maggiore di **S**;
- non contenga geni ripetuti.

Visualizzare il costo massimo e la sequenza dei geni attraversati.

>💡 **Esempio di Funzionamento**: L'utente inserisce il gene G234065 e una soglia S = 0.75, quindi clicca sul pulsante 
> "Ricerca cammino". Il programma mostra il cammino di costo massimo individuato, avente costo pari a 6.950272, 
> e la sequenza dei geni attraversati.
![esercizio2.png](img/esercizio2.png)

## Materiale Fornito
Il repository del Lab13_SE è organizzato con la struttura ad albero mostrata di seguito e contiene tutto il necessario per 
svolgere il laboratorio:

```code
Lab13_SE/
├── database/
|   ├── connector.cnf (CAMBIARE LA PORTA SE NECESSARIO)
|   ├── DB_connect.py 
│   └── DAO.py
│
├── model/
│   ├── model.py (DA COMPLETARE: 1 metodo)
│   ├── gene.py
│   └── interaction.py
│
├── UI/
│   ├── alert.py
│   ├── controller.py
│   └── view.py
│
├── genes_small.sql (DA IMPORTARE)
├── Guida esame in laboratorio v03.pdf
├── requirements.txt
└── main.py (DA ESEGUIRE)
 ```

📝 **Da implementare: solo il file `model/model.py`**, nel metodo marcato con `# TODO`:
- `ricerca_cammino()` (esercizio 2)

⚠️ Il file `connector.cnf` contiene le credenziali di accesso al database: modificarle se necessario.
