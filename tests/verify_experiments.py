import subprocess, sys, importlib, random
from pathlib import Path
root=Path(__file__).resolve().parents[1] / 'experiments'
sys.path.insert(0,str(root))
out=root.parent / 'outputs';out.mkdir(exist_ok=True)
for path in sorted(root.glob('*.py')):
 result=subprocess.run([sys.executable,str(path),'--demo'],capture_output=True,text=True,timeout=45,check=True)
 (out/(path.stem+'.txt')).write_text(result.stdout)
 print(path.name, result.stdout[-160:].strip())
def mod(name): return importlib.import_module(name)
for name in ['02_depth_first_search','02_iterative_deepening','03_a_star']:
 m=mod(name); path=m.search(m.START)
 assert path[0][1]==m.START and path[-1][1]==m.GOAL
 for (_,a),(_,b) in zip(path,path[1:]): assert b in [s for _,s in m.successors(a)]
 assert len(path)==3
 assert len(m.search(m.GOAL))==1
m=mod('01_tic_tac_toe')
assert m.choose_move('OO.XX....')==2
assert m.choose_move('XX.O.....')==2
for name in ['04_hill_climbing','05_simulated_annealing']:
 m=mod(name); assert m.conflicts(m.solve()[0])==0
m=mod('07_unification')
assert m.unify('?x',('f','?x')) is None
assert m.unify(('P','?x','?x'),('P','A','B')) is None
assert m.unify(('P','?x'),('Q','?x')) is None
assert m.unify(('P','?x','?y'),('P','?y','A'))=={'?x':'A','?y':'A'}
m=mod('08_forward_chaining')
assert ('Criminal','Robert') in m.infer(m.FACTS,m.RULES)[0]
assert ('Criminal','Robert') not in m.infer(m.FACTS-{('American','Robert')},m.RULES)[0]
m=mod('09_resolution')
assert m.refute(m.CLAUSES,(False,'Likes','John','Peanuts'))[0]
assert not m.refute([c for c in m.CLAUSES if c!=((True,'Alive','Anil'),)],(False,'Likes','John','Peanuts'))[0]
m=mod('10_alpha_beta')
def baseline(t,maximum=True):
 return t if isinstance(t,int) else (max if maximum else min)(baseline(c,not maximum) for c in t)
r=random.Random(117)
for _ in range(30):
 t=[[[r.randrange(-10,11) for _ in range(2)] for _ in range(2)] for _ in range(2)]
 assert m.evaluate(t)==baseline(t)
print('PASS: all 12 demonstrations and focused algorithm checks.')

assert mod('04_hill_climbing').solve() == ([1,3,0,2],1,8)
assert mod('05_simulated_annealing').solve() == ([2,4,1,7,5,3,6,0],882)
for name, expected in [('02_depth_first_search',3),('02_iterative_deepening',18)]:
    m=mod(name); stats={};m.search(m.START,stats=stats)
    assert stats['explored']==expected
assert mod('10_alpha_beta').evaluate([[[10,9],[14,16]],[[5,4],[50,3]]])==10
print('PASS: notebook solutions and counts match.')
