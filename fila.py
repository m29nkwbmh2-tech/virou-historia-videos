# python3 fila.py proximo  -> mostra o próximo vídeo e avisa se ele já saiu
# python3 fila.py feito    -> confere no perfil, marca como postado e envia
import json,sys,subprocess,datetime,time
q=json.load(open('fila.json'));x=next((i for i in q if i['status']=='na fila'),None)
if not x: print('FILA VAZIA');sys.exit()
def perfil(): return subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','https://www.tiktok.com/embed/@virouhistoriiaa'],capture_output=True,text=True).stdout
chave=json.dumps(x['legenda'].split('#')[0].strip()[:28],ensure_ascii=False)[1:-1]
if sys.argv[1]=='proximo':
    h=perfil();print('JA SAIU, NAO POSTE' if chave in h else 'PODE POSTAR' if len(h)>5000 else 'PERFIL NAO ABRIU, confira pelo Windsor');print('https://raw.githubusercontent.com/m29nkwbmh2-tech/virou-historia-videos/main/'+x['arquivo']);print(x['legenda']);print('restam na fila:',sum(i['status']=='na fila' for i in q))
else:
    ok=False
    for _ in range(6):
        if chave in perfil(): ok=True;break
        time.sleep(15)
    if not ok: print('AINDA NAO APARECEU, nada foi marcado');sys.exit()
    x['status']='postado';x['data']=str(datetime.date.today());json.dump(q,open('fila.json','w'),ensure_ascii=False,indent=1);print('NO AR, marcado; restam',sum(i['status']=='na fila' for i in q))
