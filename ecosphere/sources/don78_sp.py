# -*- coding: utf-8 -*-
"""Découpage en sous-parties des chapitres 27 et 28, au format de la banque
de quiz v223 : clé, libellé, intervalle de blocs [a, b) et partie d'origine.

Les bornes sont celles de l'énumération de blocs de l'application : elles
proviennent de blocs_2728.json et doivent être recalculées si le cours change.
"""

SP27 = [
 ('c27-01',    0,  352, "Fonctions du SMI, monnaie internationale et privilège exorbitant",
  "Introduction — Pourquoi le système monétaire international est-il fondamental ?"),
 ('c27-02',  352,  565, "L’étalon-or : diffusion, Currency School, règles et points d’or",
  "L’étalon-or : un système monétaire international au service de la première mondialisation"),
 ('c27-03',  565,  724, "Le mécanisme de Hume et le coût de l’ajustement déflationniste",
  "L’étalon-or permet un rééquilibrage automatique des balances des paiements"),
 ('c27-04',  724,  924, "La livre sterling, l’hégémonie britannique et les prémices de Triffin",
  "La livre sterling : une monnaie internationale au cœur de l’étalon-or"),
 ('c27-05',  924, 1028, "La Première Guerre mondiale et l’effondrement de l’étalon-or classique",
  "De la Première Guerre mondiale aux guerres monétaires des années 1930"),
 ('c27-06', 1028, 1231, "Monnaie forte, hyperinflation et franc Poincaré : trois stratégies",
  "Les années 1920 : des stratégies monétaires nationales divergentes"),
 ('c27-07', 1231, 1353, "La conférence de Gênes et l’étalon de change-or",
  "La conférence de Gênes de 1922 : une tentative de reconstruction du SMI"),
 ('c27-08', 1353, 1405, "La crise de 1929 et la démondialisation commerciale et financière",
  "La crise de 1929 provoque une démondialisation commerciale et financière"),
 ('c27-09', 1405, 1579, "Guerre des monnaies des années 1930 et bilan de l’entre-deux-guerres",
  "Les années 1930 : l’effondrement de l’étalon de change-or et la guerre des monnaies"),
 ('c27-10', 1579, 1663, "La conférence de Bretton Woods et la coopération d’après-guerre",
  "La conférence de Bretton Woods : la reconstruction d’un ordre monétaire coopératif"),
 ('c27-11', 1663, 1790, "Plan Keynes et plan White : deux architectures monétaires",
  "Keynes et White : deux conceptions opposées du système monétaire international"),
 ('c27-12', 1790, 1911, "Changes fixes mais ajustables : parités, marges et dévaluation",
  "Le fonctionnement du système de Bretton Woods : des changes fixes mais ajustables"),
 ('c27-13', 1911, 2030, "Le FMI : quotes-parts, financement et conditionnalité",
  "Le FMI : l’institution chargée de garantir la stabilité monétaire internationale"),
 ('c27-14', 2030, 2184, "Le dollar « roi soleil », le dollar gap et le plan Marshall",
  "Un système asymétrique : le dollar devient le « roi soleil » du SMI"),
 ('c27-15', 2184, 2254, "Les quatre dimensions du privilège exorbitant américain",
  "L’internationalisation du dollar procure aux États-Unis des « privilèges exorbitants »"),
 ('c27-16', 2254, 2385, "Dilemme de Triffin, crise de l’or et effondrement de 1971",
  "Des difficultés à la crise du système monétaire international de Bretton Woods"),
 ('c27-17', 2385, 2481, "Les DTS, leurs limites et les accords de la Jamaïque",
  "Une organisation internationale limitée et un flottement aux résultats décevants"),
 ('c27-18', 2481, 2568, "Les promesses des changes flottants et leur démenti",
  "Les arguments en faveur des changes flottants et la réalité observée"),
 ('c27-19', 2568, 2677, "Coopération monétaire : Plaza, Louvre, serpent et SME",
  "L’expérience difficile des changes flottants : instabilité et coopération"),
 ('c27-20', 2677, 2810, "Dédollarisation, BRICS et guerre des monnaies 2.0",
  "Les BRICS, la dédollarisation et les nouvelles rivalités monétaires"),
 ('c27-21', 2810, 2925, "Les monnaies numériques de banque centrale et l’euro numérique",
  "Les monnaies numériques de banque centrale : une nouvelle concurrence monétaire"),
 ('c27-22', 2925, 3005, "Les dysfonctionnements du SMI contemporain",
  "Le système monétaire international actuel présente des dysfonctionnements majeurs"),
 ('c27-23', 3005, 3103, "La suprématie durable du dollar et le nouveau dilemme de Triffin",
  "Le dollar conserve une suprématie internationale malgré le recul relatif américain"),
 ('c27-24', 3103, 3238, "Diversification des réserves, yuan et euro face au dollar",
  "La diversification des réserves et l’absence de successeur crédible au dollar"),
 ('c27-25', 3238, 3344, "Trois scénarios pour l’avenir du système monétaire international",
  "L’avenir du SMI : polycentrisme, affirmation de l’euro ou maintien du dollar"),
]

SP28 = [
 ('c28-01',    0,   58, "Circuits de financement, soldes sectoriels et identité CC = S − I",
  "Introduction — Le système financier relie les capacités aux besoins de financement"),
 ('c28-02',   58,  131, "Autofinancement, débat sur l’épargne et financement par crédit",
  "Les entreprises disposent de plusieurs modes de financement"),
 ('c28-03',  131,  167, "Actions, obligations, fonds prêtables et effet d’éviction",
  "Le financement de marché distingue les actions et les obligations"),
 ('c28-04',  167,  202, "Hicks et les trois périodes du financement de l’économie",
  "De l’économie d’endettement au retour des marchés financiers"),
 ('c28-05',  202,  281, "Financer l’innovation et la transition écologique",
  "L’innovation et la transition écologique exigent des financements spécifiques"),
 ('c28-06',  281,  344, "Compartiments du marché, instruments et décloisonnement",
  "Le marché mondial des capitaux est composé de segments interconnectés"),
 ('c28-07',  344,  409, "Des systèmes financiers nationaux encadrés à l’ouverture",
  "La formation du marché mondial et les avantages attendus"),
 ('c28-08',  409,  503, "Les 3D de Bourguinat et les avantages attendus de la globalisation",
  "La globalisation financière et ses avantages attendus"),
 ('c28-09',  503,  612, "Investisseurs institutionnels, capitalisme actionnarial et finance de l’ombre",
  "Les acteurs internationaux et les sources d’instabilité"),
 ('c28-10',  612,  636, "L’autorégulation attendue par les prix et ses limites",
  "La globalisation financière a généré de l’instabilité financière"),
 ('c28-11',  636,  795, "Déséquilibres extérieurs, position extérieure nette et sudden stop",
  "La persistance des déséquilibres extérieurs mondiaux"),
 ('c28-12',  795,  958, "Crises de change et de dette souveraine : les trois générations",
  "La multiplication des crises de change et de dette souveraine"),
 ('c28-13',  958,  996, "La stabilité hégémonique et le rôle d’assureur des États-Unis",
  "La stabilité hégémonique"),
 ('c28-14',  996, 1090, "Filet de sécurité mondial, FMI et prévention des crises",
  "Les régulations face aux crises de change et de dette extérieure"),
]


def liste(sp):
    return [{'cle': c, 'lib': lib, 'a': a, 'b': b, 'partie': partie}
            for (c, a, b, lib, partie) in sp]


SP = {'27': liste(SP27), '28': liste(SP28)}


def cle_du_bloc(ch, b):
    """Clé de sous-partie contenant le bloc b."""
    for s in SP[str(ch)]:
        if s['a'] <= b < s['b']:
            return s['cle']
    return SP[str(ch)][-1]['cle']


if __name__ == '__main__':
    import json
    import io
    B = json.load(io.open('blocs_2728.json', encoding='utf-8'))
    for k in ('27', '28'):
        L = SP[k]
        assert L[0]['a'] == 0
        assert L[-1]['b'] == len(B[k]), (k, L[-1]['b'], len(B[k]))
        for x, y in zip(L, L[1:]):
            assert x['b'] == y['a'], (x['cle'], y['cle'])
        tailles = [s['b'] - s['a'] for s in L]
        print('ch', k, len(L), 'sous-parties · blocs', min(tailles), 'à',
              max(tailles), '· moyenne', sum(tailles) // len(tailles))
