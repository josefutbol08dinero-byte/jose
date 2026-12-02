import json,re,sys,os
CFG={
'01_electricidad':('engineer',{}),'02_amberes':('detective',{}),'03_cerebro_sueno':('sleeper',{'cerebro':'scientist'}),
'04_motor_auto':('mechanic',{}),'05_cajero_automatico':('banker',{}),'06_fortaleza':('detective',{}),
'07_ojos':('doctor',{}),'08_gps':('traveler',{}),'09_herida':('doctor',{}),'10_gardner':('detective',{}),
'11_refrigerador':('homeowner',{}),'12_pulmones':('doctor',{}),'13_cohete':('astronaut',{}),'14_abagnale':('pilot',{}),
'13_bitcoin':('banker',{}),'14_dbcooper':('cooper',{}),
}
def pick_act(t,i,n):
    l=t.lower()
    if i==0: return 'point'
    if i==n-1: return 'wave'
    if '¿' in t and i>0: return 'think'
    if re.search(r'millones|toneladas|enorme|increíble|nunca|imposible|miles de|sorpren|explot|choc',l): return 'shock'
    if re.search(r'peligro|problema|pero |falla|muert|miedo|riesgo|pierde|calor|dolor|herida',l): return 'worry'
    if re.search(r'por fin|listo|logr|éxito|así nace|perfecto|ganó|gracias',l): return 'cheer'
    if re.search(r'primero|luego|después|entonces|ahora|cuarto|tercer|segundo',l): return 'point'
    if re.search(r'no sabe|quién|misterio|nadie|por qué|cómo',l): return 'shrug'
    return ['talk','present','talk','point'][i%4]
def role_for(t,base):
    l=t.lower()
    if re.search(r'polic|fbi|detuv|agente|investig',l): return 'cop'
    if re.search(r'ladron|ladrón|banda|robaron|robó|atrac|bandido',l): return 'thief'
    return base
def run(pid):
    D=f'proyectos/{pid}/script.json'
    if not os.path.exists(D): return
    s=json.load(open(D));base=CFG.get(pid,('homeowner',{}))[0];n=len(s['scenes'])
    for i,x in enumerate(s['scenes']):
        act=pick_act(x['text'],i,n);role=role_for(x['text'],base)
        key=(x.get('key') or '').strip();hold=None
        if i%3==1 and 0<len(key.split())<=3 and act not in('shock','cheer','wave'):hold=key.upper();act='hold'
        x['hero']=dict(role=role,act=act,side=-1 if i%2==0 else 1,seed=i,hold=hold)
    json.dump(s,open(D,'w'),ensure_ascii=False,indent=1);print(pid,n,'héroes')
for a in (sys.argv[1:] or CFG):run(a)
