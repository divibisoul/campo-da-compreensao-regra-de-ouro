import csv,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import rcParams
root=Path(__file__).parent
d=json.loads(((root/'progress.json') if (root/'progress.json').exists() else (root/'SOUL-progresso-unico-20261230.json')).read_text())
meta,rows=d['metadata'],d['rows']
with (root/'SOUL-progresso-unico-20261230.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['group','label','done','total','percent','unit','scope','proof'],delimiter=';');w.writeheader();w.writerows(rows)
lines=['# SOUL · uma missão que se expande','',f'**Snapshot:** {meta["snapshot_local"]}.','',meta['method'],'','| Etapa/critério | Verificado | % | Limite |','|---|---:|---:|---|']
for r in rows:
 n='N/M' if r['done'] is None else f'{r["done"]}/{r["total"]}';p='N/M' if r['percent'] is None else f'{r["percent"]:g}%'.replace('.',',');lines.append(f'| {r["label"]} | {n} | {p} | {r["scope"]} |')
lines+=['','## Critérios de conclusão dos marcos discretos','','- **HortaCore (3/4):** identificar mecanismo e contratos; executar guarda e correção nativa; comprovar casos preventivo/generativo; testar integração HortaCore com cada dono (N01 local + 4 referências remotas em duas provas, cinco pendentes).','- **Matriz–aprendizado/agentes (2/4):** inventariar; provar as seis funções nativas; demonstrar agentes ativos completos sem custo; cobrir todas as células e escalas. Últimos dois pendentes.','- **Espelho/S1–S4 (3/4):** código CC–RO testado; prova focal autenticada na SARA; regressão integral e PR da integração SARA; prova ampliada nos donos. Último pendente.','- **Front-ends (3/4):** um efeito nativo em cada N04/N05/N06; consolidação reversível em uma interface. Consolidação pendente.','- **DeepSeek (1/2):** prompt entregue; resposta técnica verificada e assimilada, pendente.','','## Evidências de referência','']
for r in rows:lines.append(f'- **{r["label"]}:** {r["proof"]}')
lines+=['','## Novos subcritérios da mesma missão','','Revisão V2: 10/10 registros revisados, 5 cadeias F/P/L/R preexistentes e 5 candidatas derivadas das fontes; 8/10 E2 históricos, dois frutos staged permanecem lacuna. Dois NOVOS frutos lógicos foram avaliados e persistidos em #67/#81, cobertura por dono 10/10 em recortes distintos. Nenhum retro-upgrade. Não promova E3–E5; N06 #59 reconciliou #63/#66; SARA #79/N06 #60/N07 #215 provaram permissão específica em duas execuções sem reuso. Identidade Sandhi registrada localmente: 10/10 donos, esse critério não prova todas as relações/junções, FPLR proprietário, E2–E5, HERDADA ou produção. Prova local única de 10 novos efeitos/10 frutos e 41 fatos reabertos também pelo leitor anterior. Sete ACKs exportaram hash, três logs não. 0/10 E0–E5: nenhum aceite integral demonstrado neste recorte. Casos duais nativos por dono, 2/10: SARA já havia demonstrado prevenção e nova capacidade (#73/#74; 1/10 retrospectivo), N07 #214/SARA #76 agora uma aplicação e mesmo identificador sem novo efeito. O subcritério torna visível avanço parcial, não modifica denominador ou definição do Gate positivo (1/10). Histórico N07 #204 revisto sem treino, seis lacunas. Na prova nova: três lacunas temporais restantes, Espelho BLOCKED +17 lacunas, 270/270 testes SARA e 24 pacotes Go aprovados (Ray externo preexistente excluído). Sem durabilidade externa ou aprovação de habilidade.','','As 27 posições têm definição estrutural, não cobertura de runtime. Os 270 testes de ligação não substituem prova de cada efeito nativo. 964 heads auditadas não equivalem a branches executadas. Sem percentual global ponderado sem denominador validado.','','O próximo snapshot preservará este registro e os anteriores. Nenhuma diretriz inicia um projeto separado.']
(root/'SOUL-progresso-unico-20261230.md').write_text('\n'.join(lines)+'\n')
rcParams['font.family']='DejaVu Sans';rcParams['svg.fonttype']='none'
fig=plt.figure(figsize=(10.7,22.2),dpi=150,facecolor='#0b1321')
ax=fig.add_axes([.065,.09,.87,.79]);ax.set_xlim(0,112);ax.set_ylim(-.3,len(rows)*1.16+2.3);ax.axis('off')
fig.text(.065,.945,'SOUL  |  UMA MISSÃO ÚNICA',color='#f4f8ff',fontsize=24,weight='bold')
fig.text(.067,.917,'Progresso por critério verificável · 30/12/2026 · 21h43 BRT',color='#9db4cc',fontsize=12)
fig.text(.067,.897,'Os níveis se retroalimentam; nenhuma diretriz substitui as anteriores.',color='#c1d2e3',fontsize=11)
ys=len(rows)*1.16+1.65;last=None
for r in rows:
 if r['group']!=last:
  ax.text(0,ys+.34,r['group'].upper(),fontsize=10.4,color='#85d2df',weight='bold',va='center');ys-=.45;last=r['group']
 y=ys
 c='#46d2ac' if r['percent']==100 else '#52a9ee' if r['percent'] is not None and r['percent']>0 else '#b984e7' if r['percent']==0 else '#78869b'
 ax.text(0,y+.33,r['label'],color='#f4f8ff',fontsize=11.7,weight='semibold',va='center')
 ax.text(112,y+.33,'N/M' if r['percent'] is None else f'{r["percent"]:g}%'.replace('.',','),color=c,fontsize=13.1,weight='bold',ha='right',va='center')
 ax.add_patch(FancyBboxPatch((0,y-.02),100,.22,boxstyle='round,pad=0.01,rounding_size=0.10',facecolor='#26364a',edgecolor='none'))
 if r['percent'] is not None and r['percent']>0:ax.add_patch(FancyBboxPatch((0,y-.02),r['percent'],.22,boxstyle='round,pad=0.01,rounding_size=0.10',facecolor=c,edgecolor='none'))
 if r['percent'] is None:ax.text(50,y+.09,'sem cobertura mensurada',fontsize=8.5,color='#9eb0c5',ha='center',va='center')
 n='N/M' if r['done'] is None else f'{r["done"]}/{r["total"]}';ax.text(0,y-.25,f'{n} · {r["unit"]}',color='#aabed3',fontsize=9.2,va='center')
 ys-=1.12
fig.text(.066,.055,'Percentual = concluído ÷ critério definido. 100% de uma barra vale só no escopo indicado.',color='#d5e1ee',fontsize=10)
fig.text(.066,.033,'Não é percentual global do aplicativo. N/M = ainda não mensurado. Sem implantação em produção.',color='#9db4cc',fontsize=9.4)
for ext in ('png','svg'):fig.savefig(root/f'SOUL-progresso-unico-20261230.{ext}',facecolor=fig.get_facecolor(),bbox_inches='tight',pad_inches=.22)


