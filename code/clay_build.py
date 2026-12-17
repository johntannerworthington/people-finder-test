import json,subprocess,os,sys
X='clay/'; C=os.path.expanduser('~/.local/bin/clay')
def clay(*a):
    r=subprocess.run([C,*a],capture_output=True,text=True)
    if r.returncode: print('ERR',a[:4],r.stderr[:900]); sys.exit(1)
    return json.loads(r.stdout)
D,N,TI,XC,BO='{{domain}}','{{name}}','{{titles}}','{{excludes}}','{{titles_or}}'
P={'clay':('e251a70e-46d7-4f3a-b3ef-a211ad3d8bd2','cpj-find-lists-of-people-v2',dict(company_identifier=D,company_identifier_type='=company_domain',job_title_keywords=TI,job_title_exclude_keywords=XC,limit=3)),
'icypeas':('303cd8bc-26dc-4c8c-bd5a-e94528d6c77d','icypeas-find-people-at-company',dict(currentCompanyDomain=D,currentJobTitle=TI,currentJobTitleExclude=XC,limit=3)),
'surfe':('9999ca96-c8c0-4ab5-a6c1-0583f1e19971','surfe-find-people-at-company',dict(company_domain=D,job_titles=TI,limit=3)),
'prospeo':('48a31bbb-63e6-4461-8a62-d88bb2cd6b0f','prospeo-find-people-at-company',dict(company_domain=D,person_job_title_include=TI)),
'forager':('691e786f-5b47-4cf7-bdd5-50f72318b46c','forager-find-people-at-company',dict(domain=D,job_title=BO,max_results=3)),
'openmart':('8242cd97-37b4-4318-b25d-d46d1059f834','openmart-find-smb-decision-makers',dict(domain=D,company_name=N,max_k=3))}
keys=['domain','name','titles','excludes','titles_or']
if __name__=='__main__':
    os.makedirs('clay',exist_ok=True)
    wf=clay('workflows','create','--name','People finder test: company + titles'); w=wf['id']; print(w,wf.get('url'))
    t=clay('workflows','triggers','create',w,'--input',json.dumps(dict(triggerType='manual',inputSchema=dict(type='object',properties={k:dict(type='string') for k in keys},required=keys))))
    tn=t.get('workflowNodeId') or clay('workflows','triggers','get',t['resourceId'])['workflowNodeId']
    c=clay('workflows','nodes','create',w,'--input',json.dumps(dict(nodeType='code',name='Inputs',incomingEdges=[dict(sourceNode=tn)],
      inputSchema={k:dict(type='string',sourceNodeId=tn,sourcePath='$.'+k) for k in keys},outputSchema={k:dict(type='string',description=k) for k in keys},
      code="def handler(context):\n    return {k: context.get_input(k) for k in %r}\n"%keys)))['nodeId']
    ids={}
    for n,(pk,k,m) in P.items():
        mp={a:(dict(type='reference',expression=v) if str(v)[:2]=='{{' else dict(type='static',value=v[1:] if str(v)[:1]=='=' else v)) for a,v in m.items()}
        r=clay('workflows','nodes','create',w,'--input',json.dumps(dict(nodeType='tool',name=n,onFailure='continue_empty',incomingEdges=[dict(sourceNode=c)],inputSchema=dict(type='object',properties={q:dict(type='string',sourceNodeId=c,sourcePath='$.'+q) for q in keys}),tools=[dict(toolType='clay_action',actionKey=k,actionPackageId=pk,inputMappingConfig=mp)])))
        ids[n]=r['nodeId']; print(n,r['nodeId'],[u for u in r.get('appliedUpdates') or [] if not u['success']])
    json.dump(dict(w=w,trigger=t['resourceId'],code=c,ids=ids),open(X+'wf.json','w'))
