import csv,re,collections,json,sys
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8')))
T={
 'Paywall / pas d\'essai / pas de gratuit':r"paywall|pay[- ]?wall|no free|not free|free trial|trial|without pay|have to pay|must pay|pay to|can.?t afford|afford|payant|gratuit|essai|sans payer|tout est payant|achat obligatoire|tester",
 'Prix jugé trop cher':r"expensive|overpriced|price|pricey|too much|cher|prix|\$\s?\d|\d+\s?€|insane",
 'Facturation / remboursement / prélèvement':r"refund|charged|charge[sd]? me|cancel|billing|dispute|rembours|prélev|prelev|rétractation|retractation|résili",
 'Publicité trompeuse / arnaque':r"scam|arnaque|mensong|trompe|predator|exploit|false advertis|misleading|says free|advertised|pub sponsoris|deceptive",
 'Bugs / technique':r"glitch|bug|crash|freez|stuck|won.?t load|not load|loading|error|doesn.?t work|not working|stopped working|plant|bloqu|ne fonctionne|marche pas|impossible de|can.?t (log|enter|get|even)",
 'Ergonomie / complexité':r"complicated|confusing|hard to (use|navigate)|not user friendly|compliqué|complique|ergonom|navigation|pas intuitif|too many steps",
 'Scanner repas / photo / code-barres':r"scan|photo|barcode|code[- ]barre|picture",
 'Recettes / plan repas':r"recipe|meal plan|meal prep|meals|recette|repas|menu",
 'Suivi cycle / symptômes':r"cycle|period|symptom|règles|regles|symptôme|symptome|phase",
 'Nutrition / macros / calories':r"macro|calorie|protein|sugar|carb|glyc|calori|protéine|grammage|quantit",
 'Anti-inflammatoire':r"inflamm",
 'Objectif perte de poids':r"weight|poids|kilo|kg|lbs|minceur|lost \d",
 'Exercices / sport':r"workout|exercise|yoga|sport|séance|seance|exercice",
 'Humain : coach / support / créatrice':r"support|customer service|coach|team|équipe|equipe|human|humain|sarah|tallene|creator|créatrice|visio|kindness|kind",
 'Chat / IA':r"(?-i:\bAI\b|\bIA\b)|chatbot|\bchat\b|ask question|intelligence artificielle",
 'Communauté':r"community|communauté|communaute|sisterhood|cysters|live call",
 'Éducation / comprendre son corps':r"understand|learn|informati|comprendre|apprend|explication|science",
 'Contenu générique / trouvable ailleurs':r"google|anywhere|internet|youtube|basic|générique|generique|trouvable|rien d.original|nothing new",
 'Intégrations (montre, Santé, eau, pas)':r"apple health|garmin|watch|montre|steps|water|\beau\b|pas quotidien|fitbit",
 'Personnalisation / inclusion':r"personali|tailor|custom|adapt|personnalis|culturally|breastfeed|allaite|vegan|végé|gluten|lactose|halal|plusieurs catégories",
}
rx={k:re.compile(v,re.I) for k,v in T.items()}
for r in R:
    t=(r['titre']+' '+r['texte'])
    r['themes']=[k for k,v in rx.items() if v.search(t)]
n=len(R); pos=[r for r in R if int(r['note'])>=4]; neg=[r for r in R if int(r['note'])<=2]
print('Total',n,'positifs(4-5)',len(pos),'négatifs(1-2)',len(neg),'neutres(3)',n-len(pos)-len(neg))
print('%-44s %5s %8s %8s'%('Thème','total','% des +','% des -'))
rows=[]
for k in T:
    a=sum(k in r['themes'] for r in R); p=sum(k in r['themes'] for r in pos); m=sum(k in r['themes'] for r in neg)
    rows.append((k,a,100*p/len(pos),100*m/len(neg)))
for k,a,p,m in sorted(rows,key=lambda x:-x[1]):
    print('%-44s %5d %7.0f%% %7.0f%%'%(k,a,p,m))
# FR only
FR=[r for r in R if r['pays']=='fr']; fp=[r for r in FR if int(r['note'])>=4]; fn=[r for r in FR if int(r['note'])<=2]
print('\nFRANCE seulement: total',len(FR),'pos',len(fp),'neg',len(fn))
for k in T:
    a=sum(k in r['themes'] for r in FR)
    if a: print('%-44s %4d  +%3d  -%3d'%(k,a,sum(k in r['themes'] for r in fp),sum(k in r['themes'] for r in fn)))
json.dump([{**r} for r in R],open('coded.json','w'),ensure_ascii=False)
# clusters
c=collections.Counter((r['app'],r['date']) for r in R if int(r['note'])==5)
print('\nPics de 5* le même jour (>=5):',[(a,d,k) for (a,d),k in c.most_common() if k>=5])
