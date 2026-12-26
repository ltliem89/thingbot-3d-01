from w08_firmware_skeleton import W08,deadband,ramp,CREEP
checks=[]
def ck(name,cond):checks.append((name,bool(cond)))
def armed():
 w=W08();w.step(packet_age_ms=0,neutral=True,start_edge=False,dt=.3);w.step(packet_age_ms=0,neutral=True,start_edge=True,dt=.01);return w
ck('deadband0',deadband(0)==0);ck('deadband_in',deadband(.07)==0);ck('deadband_edge',deadband(.08)==0);ck('deadband_pos',deadband(.5)>0);ck('deadband_neg',deadband(-.5)<0);ck('deadband_max',abs(deadband(1)-1)<1e-9)
ck('ramp_limit',ramp(0,1,.01)==.02);ck('ramp_down',ramp(1,0,.01)==.97);ck('ramp_target',ramp(.99,1,1)==1)
w=W08();ck('boot_no_output',w.step(packet_age_ms=0,neutral=False,start_edge=False,throttle=1)['M1']==0)
w=W08();w.step(packet_age_ms=0,neutral=True,start_edge=False,dt=.299);ck('neutral299_no_arm',not w.step(packet_age_ms=0,neutral=True,start_edge=True,dt=0)['armed'])
w=W08();w.step(packet_age_ms=0,neutral=True,start_edge=False,dt=.3);ck('neutral300_arm',w.step(packet_age_ms=0,neutral=True,start_edge=True,dt=0)['armed'])
w=armed();ck('packet150_ok',w.step(packet_age_ms=150,neutral=True,start_edge=False)['armed'])
w=armed();r=w.step(packet_age_ms=151,neutral=True,start_edge=False,throttle=1);ck('packet151_stop',r['M1']==0 and r['fault']=='LINK_LOST')
ck('no_auto_resume',not w.step(packet_age_ms=0,neutral=False,start_edge=False,throttle=1)['armed'])
w=armed();ck('stop_wins',w.step(packet_age_ms=0,neutral=True,start_edge=True,stop=True)['fault']=='STOP')
for s in ['FAIL','UNKNOWN','STALE','OUT_OF_RANGE']:
 w=armed();r=w.step(packet_age_ms=0,neutral=True,start_edge=False,nuoc=s,dat_cmd=True);ck('nuoc_lock_'+s,r['fault']=='NUOC_LOCKS_DAT' and r['M4']==0)
w=armed();ck('nuoc_pass_dat_allowed',w.step(packet_age_ms=0,neutral=True,start_edge=False,nuoc='PASS',dat_cmd=True)['fault'] is None)
w=armed();r=w.step(packet_age_ms=0,neutral=False,start_edge=False,throttle=1,creep=True,dt=1);ck('creep_cap',abs(r['M1'])<=CREEP)
w=armed();r=w.step(packet_age_ms=0,neutral=False,start_edge=False,throttle=1,dt=.01);ck('output_ramped',r['M1']==.02)
w=armed();r=w.step(packet_age_ms=0,neutral=False,start_edge=False,throttle=.05,dt=1);ck('stick_deadband_zero',r['M1']==0)
w=armed();r=w.step(packet_age_ms=999,neutral=False,start_edge=False);ck('safe_hold',r['S5_hold'] and r['M3']==0 and r['M4']==0)
for i in range(9):ck(f'rearm_cycle_{i}',armed().armed)
print(f"{sum(v for _,v in checks)}/{len(checks)} PASS")
for n,v in checks:
 if not v:print('FAIL',n)
raise SystemExit(0 if all(v for _,v in checks) else 1)
